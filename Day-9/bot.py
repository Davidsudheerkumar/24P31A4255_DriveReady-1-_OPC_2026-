"""Telegram interface for SolarSentry AI. Run with: python bot.py"""
import asyncio
import logging
import os
import re
import uuid
from pathlib import Path

from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ContextTypes, filters,
)
from langgraph.types import Command
from langgraph.errors import GraphRecursionError

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    handlers=[logging.FileHandler(BASE_DIR / "solarsentry.log", encoding="utf-8"), logging.StreamHandler()],
)
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger("solarsentry.telegram")

from team import graph  # noqa: E402
from tools import analyze_site, DATA_DIR  # noqa: E402

try:
    OWNER_CHAT_ID = int(os.getenv("OWNER_CHAT_ID", "0") or "0")
except ValueError:
    OWNER_CHAT_ID = 0
# thread_id -> original requester chat id. For a demo, keep the bot process running
# until the owner has approved or declined all pending reports.
pending: dict[str, int] = {}


def run_graph(payload, thread_id: str):
    config = {"configurable": {"thread_id": thread_id}, "recursion_limit": 12}
    return graph.invoke(payload, config)


def report_preview(report: dict) -> str:
    return (
        "☀️ SOLARSENTRY AI — INCIDENT REPORT\n\n"
        f"Site: {report.get('site_id', 'Unknown')}\n"
        f"Date: {report.get('date', 'Unknown')}\n"
        f"Status: {report.get('status', 'Unknown')}\n"
        f"Expected generation: {report.get('expected_kwh', 'N/A')} kWh\n"
        f"Actual generation: {report.get('actual_kwh', 'N/A')} kWh\n"
        f"Energy shortfall: {report.get('shortfall_kwh', 'N/A')} kWh\n"
        f"Performance loss: {report.get('performance_loss_percent', 'N/A')}%\n"
        f"Estimated revenue impact: ₹{report.get('estimated_revenue_impact_rs', 'N/A')}\n\n"
        f"AI investigation:\n{report.get('investigation', 'Not available')}\n\n"
        f"Recommended next step:\n{report.get('recommended_next_step', 'Review the evidence.') }"
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "☀️ Welcome to SolarSentry AI!\n\n"
        "I monitor solar generation, detect performance drops, investigate available evidence, "
        "and estimate possible revenue impact.\n\n"
        "Try these commands:\n"
        "/check SITE-001 — investigate performance\n"
        "/report SITE-001 — prepare an incident report\n"
        "/sites — show sample sites\n"
        "/myid — show your Telegram chat ID\n"
        "/help — show help\n\n"
        "You can also send a message such as: Check performance for SITE-001"
    )
    await update.effective_message.reply_text(text)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await start(update, context)


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(f"Your Telegram chat ID is: {update.effective_chat.id}")


async def sites(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    lines = ["📊 SolarSentry demo sites:"]
    for site_id in ("SITE-001", "SITE-002", "SITE-003"):
        item = analyze_site(site_id)
        if item.get("found"):
            lines.append(
                f"\n{site_id} — {item['status']}\n"
                f"Expected: {item['expected_kwh']} kWh | Actual: {item['actual_kwh']} kWh\n"
                f"Shortfall: {item['shortfall_kwh']} kWh"
            )
    await update.effective_message.reply_text("\n".join(lines))


async def check_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.effective_message.reply_text("Usage: /check SITE-001")
        return
    site_id = context.args[0].upper()
    if not re.fullmatch(r"SITE-\d+", site_id):
        await update.effective_message.reply_text("Please use a site ID such as SITE-001.")
        return
    await process_request(update, context, f"Check performance for {site_id}")


async def report_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.effective_message.reply_text("Usage: /report SITE-001")
        return
    site_id = context.args[0].upper()
    if not re.fullmatch(r"SITE-\d+", site_id):
        await update.effective_message.reply_text("Please use a site ID such as SITE-001.")
        return
    await process_request(update, context, f"Create incident report for {site_id}")


async def process_request(update: Update, context: ContextTypes.DEFAULT_TYPE, message: str) -> None:
    requester_chat_id = update.effective_chat.id
    thread_id = str(uuid.uuid4())
    status_message = await update.effective_message.reply_text("🔎 SolarSentry AI is checking the site data. Please wait...")
    try:
        result = await asyncio.to_thread(run_graph, {"message": message}, thread_id)
    except GraphRecursionError:
        await status_message.edit_text("The workflow took too long. Please try again.")
        return
    except Exception as exc:
        log.exception("Workflow failed")
        # Keep credentials and raw exception details out of Telegram replies.
        await status_message.edit_text("The workflow could not complete. Please check the VS Code terminal and solarsentry.log.")
        return

    if "__interrupt__" in result:
        interrupt_value = result["__interrupt__"][0].value
        report = interrupt_value.get("report", {})
        if not OWNER_CHAT_ID:
            await status_message.edit_text("OWNER_CHAT_ID is missing from .env. Configure the owner's private chat ID and restart the bot.")
            return
        pending[thread_id] = requester_chat_id
        keyboard = InlineKeyboardMarkup([[
            InlineKeyboardButton("✅ Approve report", callback_data=f"approve|{thread_id}"),
            InlineKeyboardButton("❌ Decline", callback_data=f"decline|{thread_id}"),
        ]])
        preview = report_preview(report)
        try:
            await context.bot.send_message(
                chat_id=OWNER_CHAT_ID,
                text="🔐 OWNER APPROVAL REQUIRED\n\n" + preview,
                reply_markup=keyboard,
            )
        except Exception:
            pending.pop(thread_id, None)
            log.exception("Could not send approval message to owner")
            await status_message.edit_text("I prepared the report but could not message the configured owner. Check OWNER_CHAT_ID and make sure the owner has started this bot with /start.")
            return
        await status_message.edit_text("✅ Investigation completed. The incident report has been sent to the owner for approval.")
        return

    await status_message.edit_text(result.get("reply", "Request completed."))


async def approval_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not OWNER_CHAT_ID or query.from_user.id != OWNER_CHAT_ID:
        await query.answer("Only the configured owner can approve this report.", show_alert=True)
        return
    await query.answer()

    action, thread_id = query.data.split("|", 1)
    requester_chat_id = pending.get(thread_id)
    if requester_chat_id is None:
        await query.edit_message_reply_markup(reply_markup=None)
        await query.message.reply_text("This approval request has expired or was already handled. Keep the bot running during the demo.")
        return

    decision = "yes" if action == "approve" else "no"
    try:
        result = await asyncio.to_thread(run_graph, Command(resume=decision), thread_id)
        pending.pop(thread_id, None)
        await query.edit_message_reply_markup(reply_markup=None)
        await query.message.reply_text("✅ Owner approved the report." if decision == "yes" else "❌ Owner declined the report.")
        await context.bot.send_message(requester_chat_id, result.get("reply", "Owner decision processed."))
    except Exception:
        log.exception("Approval processing failed")
        await query.message.reply_text("Could not process the decision. Check the VS Code terminal and solarsentry.log.")


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = (update.effective_message.text or "").strip()
    if not message:
        return
    await process_request(update, context, message)


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing from your local .env file.")
    # OWNER_CHAT_ID may be filled after the first /myid message.
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("myid", myid))
    app.add_handler(CommandHandler("sites", sites))
    app.add_handler(CommandHandler("check", check_command))
    app.add_handler(CommandHandler("report", report_command))
    app.add_handler(CallbackQueryHandler(approval_button, pattern=r"^(approve|decline)\|"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))
    log.info("SolarSentry Telegram bot is starting")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
