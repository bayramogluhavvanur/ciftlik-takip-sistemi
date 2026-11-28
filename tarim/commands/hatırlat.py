import os
from datetime import timedelta

import requests
from django.core.management.base import BaseCommand
from django.utils import timezone

from araclar.models import Belge, Bakim
from hayvanlar.models import Asi

HATIRLATMA_GUNLERI = [30, 14, 7, 3, 1, 0]


def telegram_gonder(metin):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_idler = os.environ.get("TELEGRAM_CHAT_IDS", "")
    if not token or not chat_idler:
        raise RuntimeError("TELEGRAM_BOT_TOKEN ve TELEGRAM_CHAT_IDS ayarlanmamış.")
    for chat_id in chat_idler.split(","):
        requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            data={"chat_id": chat_id.strip(), "text": metin},
            timeout=15,
        )


def kalan_yazi(gun):
    if gun == 0:
        return "BUGÜN"
    if gun == 1:
        return "YARIN"
    return f"{gun} gün sonra"


class Command(BaseCommand):
    help = "Yaklaşan muayene, sigorta, bakım ve aşı tarihlerini Telegram'dan bildirir."

    def add_arguments(self, parser):
        parser.add_argument("--test", action="store_true", help="Deneme mesajı gönderir.")

    def handle(self, *args, **options):
        if options["test"]:
            telegram_gonder("Çiftlik Takip: deneme mesajı. Bildirimler çalışıyor.")
            self.stdout.write("Deneme mesajı gönderildi.")
            return

        bugun = timezone.localdate()
        satirlar = []

        for gun in HATIRLATMA_GUNLERI:
            hedef = bugun + timedelta(days=gun)
            kalan = kalan_yazi(gun)

            for b in Belge.objects.select_related("arac").filter(bitis_tarihi=hedef):
                satirlar.append(f"🚜 {b.arac}: {b.belge_turu} bitiyor ({kalan})")

            for k in Bakim.objects.select_related("arac").filter(sonraki_bakim_tarihi=hedef):
                satirlar.append(f"🔧 {k.arac}: {k.bakim_turu} zamanı ({kalan})")

            for a in Asi.objects.select_related("hayvan").filter(sonraki_asi_tarihi=hedef):
                satirlar.append(f"🐄 {a.hayvan}: {a.asi_adi} aşısı ({kalan})")

        if satirlar:
            telegram_gonder("Çiftlik Takip hatırlatma:\n\n" + "\n".join(satirlar))
            self.stdout.write(f"{len(satirlar)} hatırlatma gönderildi.")
        else:
            self.stdout.write("Bugün gönderilecek hatırlatma yok.")