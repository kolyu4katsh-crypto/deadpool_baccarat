import asyncio
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

TOKEN = "8316512949:AAHjer5xyDuE1M_OBoFVXVZ1_uvOxiNMEmM"
PHOTO_URL = "https://raw.githubusercontent.com/kolyu4katsh-crypto/deadpool_baccarat/main/grok_image_1770572447691.jpg"

bot = Bot(token=TOKEN)
dp = Dispatcher()

stats = {"win": 0, "loss": 0}
SUITS = ["\u2660\ufe0f", "\u2665\ufe0f", "\u2666\ufe0f", "\u2663\ufe0f"]
active_users: set = set()

QUOTES = [
    "\u0421\u043b\u0443\u0448\u0430\u0439 \u0441\u044e\u0434\u0430, \u0441\u0430\u0445\u0430\u0440\u043d\u044b\u0435 \u0442\u0440\u0443\u0441\u0438\u043a\u0438, \u0418\u0418 \u043f\u043e\u0434\u0443\u043c\u0430\u043b \u0438 \u0440\u0435\u0448\u0438\u043b...",
    "\u0415\u0441\u043b\u0438 \u044d\u0442\u043e \u043d\u0435 \u0437\u0430\u0439\u0434\u0435\u0442, \u044f \u043d\u0435 \u0432\u0438\u043d\u043e\u0432\u0430\u0442, \u044d\u0442\u043e \u0432\u0441\u0451 \u0424\u0440\u044d\u043d\u0441\u0438\u0441!",
    "\u041c\u043e\u044f \u0438\u043d\u0442\u0443\u0438\u0446\u0438\u044f \u043f\u043e\u0434\u0441\u043a\u0430\u0437\u044b\u0432\u0430\u0435\u0442 \u044d\u0442\u043e (\u0438\u043b\u0438 \u044d\u0442\u043e \u043f\u0440\u043e\u0441\u0442\u043e \u0437\u0443\u0434 \u0432 \u043d\u0435\u043f\u043e\u043b\u043e\u0436\u0435\u043d\u043d\u043e\u043c \u043c\u0435\u0441\u0442\u0435)...",
    "\u0421\u0442\u0430\u0432\u044c \u0430\u043a\u043a\u0443\u0440\u0430\u0442\u043d\u043e, \u043d\u0430\u043c \u0435\u0449\u0435 \u043d\u0430 \u0447\u0438\u043c\u0438\u0447\u0430\u043d\u0433\u0438 \u0434\u043e\u043b\u0436\u043d\u043e \u0445\u0432\u0430\u0442\u0438\u0442\u044c!",
    "\u0412\u0435\u0440\u043e\u044f\u0442\u043d\u043e\u0441\u0442\u044c \u0443\u0441\u043f\u0435\u0445\u0430 \u043f\u043e\u0447\u0442\u0438 \u0442\u0430\u043a\u0430\u044f \u0436\u0435, \u043a\u0430\u043a \u0442\u043e, \u0447\u0442\u043e \u0420\u043e\u0441\u043e\u043c\u0430\u0445\u0430 \u043c\u0435\u043d\u044f \u043e\u0431\u043d\u0438\u043c\u0435\u0442.",
    "\u041a\u0430\u0440\u0442\u044b \u043d\u0435 \u0432\u0440\u0443\u0442, \u0432 \u043e\u0442\u043b\u0438\u0447\u0438\u0435 \u043e\u0442 \u043c\u043e\u0435\u0433\u043e \u0431\u044b\u0432\u0448\u0435\u0433\u043e \u043f\u043b\u0430\u0441\u0442\u0438\u0447\u0435\u0441\u043a\u043e\u0433\u043e \u0445\u0438\u0440\u0443\u0440\u0433\u0430!",
    "\u0421\u0442\u0430\u0432\u044c \u0432\u0441\u0451! \u0428\u0443\u0447\u0443, \u043d\u0435 \u0431\u0443\u0434\u044c \u043a\u0430\u043a \u041b\u043e\u0433\u0430\u043d, \u0434\u0443\u043c\u0430\u0439 \u0433\u043e\u043b\u043e\u0432\u043e\u0439."
]


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    builder = ReplyKeyboardBuilder()
    builder.row(types.KeyboardButton(text="\u2694\ufe0f \u0422\u042b\u041a\u041d\u0423\u0422\u042c \u0412 \u0420\u0410\u041d\u0414\u041e\u041c \u2694\ufe0f"))

    welcome = (
        "<b>\U0001f534 \u041a\u0422\u041e \u042d\u0422\u041e \u0422\u0423\u0422 \u0423 \u041d\u0410\u0421? \u0421\u0412\u0415\u0416\u0415\u0415 \u041c\u042f\u0421\u041e!</b>\n"
        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
        "\u042f \u2014 <b>Baccarat Deadpool AI</b>.\n\n"
        "<i>P.S. \u041a\u043e\u0441\u0442\u044e\u043c \u043d\u0435 \u0441\u0442\u0438\u0440\u0430\u043d\u044b\u0439, \u0442\u0430\u043a \u0447\u0442\u043e \u043d\u0435 \u043f\u0440\u0438\u0436\u0438\u043c\u0430\u0439\u0441\u044f.</i>"
    )
    await message.answer_photo(
        photo=PHOTO_URL,
        caption=welcome,
        parse_mode="HTML",
        reply_markup=builder.as_markup(resize_keyboard=True),
    )


@dp.message(F.text == "\u2694\ufe0f \u0422\u042b\u041a\u041d\u0423\u0422\u042c \u0412 \u0420\u0410\u041d\u0414\u041e\u041c \u2694\ufe0f")
async def send_prediction(message: types.Message):
    user_id = message.from_user.id
    if user_id in active_users:
        await message.answer("\u23f3 <i>\u0421\u043f\u043e\u043a\u043e\u0439\u043d\u043e, \u044f \u0435\u0449\u0451 \u0437\u0430\u0440\u044f\u0436\u0430\u044e \u043f\u0438\u0441\u0442\u043e\u043b\u0435\u0442\u044b...</i>", parse_mode="HTML")
        return

    active_users.add(user_id)
    try:
        suit = random.choice(SUITS)
        conf = random.randint(10, 99)
        quote = random.choice(QUOTES)

        status_msg = await message.answer("\U0001f4fd <i>\u0417\u0430\u0440\u044f\u0436\u0430\u044e \u043f\u0438\u0441\u0442\u043e\u043b\u0435\u0442\u044b \u0438 \u0441\u0447\u0438\u0442\u0430\u044e \u043a\u0430\u0440\u0442\u044b...</i>", parse_mode="HTML")
        await asyncio.sleep(1.5)
        await status_msg.delete()

        res_text = (
            f"<b>\U0001f534 {quote}</b>\n"
            "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
            f"<b>\u041a\u0410\u0420\u0422\u0410:</b> {suit}\n"
            "<b>\u0414\u041e\u0413\u041e\u041d:</b> 1 \u0438\u0433\u0440\u0430\n"
            "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
            f"<b>\u0423\u0412\u0415\u0420\u0415\u041d\u041d\u041e\u0421\u0422\u042c:</b> {conf}% \U0001f336\n"
            f"<b>\u0423\u0421\u041f\u0415\u0425\u0418:</b> \u2705 {stats['win']} | \u274c {stats['loss']}"
        )

        kb = InlineKeyboardBuilder()
        kb.button(text="\u042f \u0411\u041e\u0413\u0410\u0422! \u2705", callback_data="stat_win")
        kb.button(text="\u0412\u0421\u0401 \u041f\u041b\u041e\u0425\u041e... \u274c", callback_data="stat_loss")

        await message.answer_photo(
            photo=PHOTO_URL,
            caption=res_text,
            parse_mode="HTML",
            reply_markup=kb.as_markup(),
        )
    finally:
        active_users.discard(user_id)


@dp.callback_query(F.data.startswith("stat_"))
async def update_stats(callback: types.CallbackQuery):
    if callback.data == "stat_win":
        stats["win"] += 1
        msg = "\u041a\u0440\u0430\u0441\u0430\u0432\u0447\u0438\u043a! \U0001f984"
    else:
        stats["loss"] += 1
        msg = "\U0001f4a9 \u0411\u044b\u0432\u0430\u0435\u0442..."

    current_caption = callback.message.caption.split("\u0423\u0421\u041f\u0415\u0425\u0418:")[0]
    new_caption = (
        f"{current_caption}\u0423\u0421\u041f\u0415\u0425\u0418: "
        f"\u2705 {stats['win']} | \u274c {stats['loss']}"
    )

    await callback.message.edit_caption(
        caption=new_caption,
        parse_mode="HTML",
        reply_markup=None,
    )
    await callback.answer(msg)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
