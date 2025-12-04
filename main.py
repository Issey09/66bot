import asyncio


from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message

from config import TOKEN, CHAT_ID

dp = Dispatcher()
bot = Bot(token=TOKEN)





@dp.message(Command("start"))
async def main(message: Message):
    await message.reply(f"Отправляй свое анонимное сообщение!")


@dp.message()
async def send_message(message: Message):
    if message.chat.id != CHAT_ID:
        await message.answer(text="⚡⚡  Сообщение отправлено!")
        if message.video:
            await bot.send_video(chat_id=1991878988, video=message.video.file_id, caption=
                                                    f"<i>* Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_video(chat_id=1887669122, video=message.video.file_id, caption=
            f"<i>* Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_video(chat_id=CHAT_ID, video=message.video.file_id, caption=
            f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")

        if message.sticker:
            await bot.send_sticker(chat_id=1991878988, sticker=message.sticker.file_id)
            await bot.send_message(chat_id=CHAT_ID, text=f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")
            await bot.send_sticker(chat_id=1887669122, sticker=message.sticker.file_id)
            await bot.send_sticker(chat_id=CHAT_ID, sticker=message.sticker.file_id)

        if message.animation:
            await bot.send_animation(chat_id=1991878988, animation= message.animation.file_id,
                                 caption=
                                         f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_animation(chat_id=1887669122, animation=message.animation.file_id,
                                     caption=
                                     f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_animation(chat_id=CHAT_ID, animation= message.animation.file_id, caption=
            f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")
        if message.document:
            await bot.send_document(chat_id=1991878988, document=message.document.file_id, caption=f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_document(chat_id=1887669122, document=message.document.file_id,
                                    caption=f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_document(chat_id=CHAT_ID, document=message.document.file_id, caption=
            f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")

        if message.photo:
            await bot.send_photo(chat_id=1991878988, photo=message.photo[-1].file_id, caption=f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_photo(chat_id=1887669122, photo=message.photo[-1].file_id,
                                 caption=f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_photo(chat_id=CHAT_ID, photo=message.photo[-1].file_id, caption=
            f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")

        if message.audio:
            await bot.send_audio(chat_id=1991878988, audio=message.audio.file_id, caption=f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_audio(chat_id=1887669122, audio=message.audio.file_id,
                                 caption=f"<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_audio(chat_id=CHAT_ID, audio=message.audio.file_id, caption=
            f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")

        if message.text:
            await bot.send_message(chat_id=1991878988, text=f"{message.text} \n \n"
                                                        "<i>Сгенирировано нейросетью</i>", parse_mode=ParseMode.HTML)
            await bot.send_message(chat_id=1887669122, text=f"{message.text} \n \n"
                                                            "<i>Сгенирировано нейросетью</i>",
                                   parse_mode=ParseMode.HTML)
            await bot.send_message(chat_id=CHAT_ID, text=f"{message.text} \n \n"
            f"Сообщение от {message.from_user.first_name}  {message.from_user.last_name} aka @{message.from_user.username}")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
