from telethon import TelegramClient, functions, types
import asyncio

# Buraya kendi bilgilerini gir
api_id = 0000000 # Kendi API ID'nizi girin
api_hash = 'GIZLI_HASH_BURAYA'
phone = '+90...' 

client = TelegramClient('session_name', api_id, api_hash)

async def main():
    await client.start(phone=lambda: input('Lütfen numaranızı (+90... formatında) girin: '))
    
    # Sadece grupları ve kanalları çekelim
    dialogs = await client.get_dialogs()
    chats = [d for d in dialogs if d.is_group or d.is_channel]

    print("--- Grupların Listesi ---")
    for i, chat in enumerate(chats):
        print(f"[{i}] {chat.name} (ID: {chat.id})")

    print("\nAyrılmak istediğiniz grupların numaralarını virgülle ayırarak yazın (örn: 1, 3, 5):")
    selection = input("Seçiminiz: ")
    
    indices = [int(s.strip()) for s in selection.split(',')]

    for index in indices:
        target = chats[index]
        try:
            print(f"{target.name} grubundan ayrılınıyor...")
            await client(functions.channels.LeaveChannelRequest(target.entity))
            # Veya eski tip gruplar için:
            # await client(functions.messages.DeleteChatUserRequest(chat_id=target.id, user_id='me'))
            print(f"Başarıyla ayrıldınız: {target.name}")
            # Spam filtresine takılmamak için kısa bir bekleme
            await asyncio.sleep(3) 
        except Exception as e:
            print(f"Hata oluştu ({target.name}): {e}")

with client:
    client.loop.run_until_complete(main())