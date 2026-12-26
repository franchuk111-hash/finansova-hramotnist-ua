#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add 2026-12-26 GitHub Pages placements: akkredit.kz (security of online loans), loans247za.com (unexpected bill case)."""
import html
import json
import os
import re

REPO = "/Users/error/gh_bl"
BASE = "https://franchuk111-hash.github.io/finansova-hramotnist-ua/"
DATE = "2026-12-26"

PAGES = [
{
 "slug": "bezopasnost-onlajn-kreditov-kak-proveryat-kreditora",
 "lang": "ru", "pub": "AKKredit.kz",
 "title": "Безопасность онлайн-кредитов в Казахстане: что проверить до отправки данных",
 "desc": "Как проверить МФО в реестре, какие данные реально нужны для заявки, признаки фишинга и что делать, если данные попали к мошенникам.",
 "h1": "Безопасность онлайн-кредитов в Казахстане: что проверить до отправки данных",
 "blurb": "Реестр, лицензия, лишние поля в анкете и признаки фишинга: как не отдать данные мошенникам. · akkredit.kz",
 "sections": [
  ("Заявка начинается не с анкеты, а с проверки кредитора",
   ["Большинство проблем с онлайн-кредитами начинается не с высокой ставки, а с того, что заявка уходит не кредитору, а посреднику или мошенническому сайту-клону. Поэтому первое действие — найти юридическое лицо, которое указано внизу страницы, и сверить его с реестром микрофинансовых организаций и сведениями о лицензии. Если на сайте нет ни названия компании, ни БИН, ни адреса — дальше читать нечего.",
    "Название бренда и название юридического лица часто разные, и это нормально. Ненормально, когда на странице нет юридического лица вообще или оно не совпадает с тем, что указано в договоре. Проверка занимает пару минут и не требует регистрации: достаточно открыть реестр и сравнить сведения.",
    "В Казахстане кредитор обязан раскрывать годовую эффективную ставку вознаграждения (ГЭСВ) и полную стоимость займа. Если этих цифр на сайте нет, а есть только «от 0,5% в день», это повод закрыть страницу."]),
  ("Какие данные действительно нужны для заявки",
   ["Для решения по микрокредиту обычно нужны удостоверение личности, ИИН, номер телефона, подтверждённый банковской картой, и иногда селфи. Всё остальное — логины от банковского приложения, коды из SMS, CVV-код карты, пароли от госуслуг — кредитору не требуется. Если форма просит что-то из этого списка, это не кредит, а попытка получить доступ к вашим деньгам.",
    "Отдельный маркер — просьба прислать фото карты с двух сторон. Номер карты для зачисления нужен, срок действия и CVV — нет. Любой сервис, который просит CVV «для проверки», стоит сразу закрыть.",
    "Проверьте адресную строку: поддельные копии часто живут на похожих доменах с лишней буквой или другим окончанием. Закладку лучше делать с официального сайта, а не по рекламной ссылке из мессенджера."]),
  ("Признаки фишинга, которые видно за минуту",
   ["Первый — давление по времени: «одобрено, но только 5 минут», «сумма сгорит через час». Настоящий кредитор не торопит с подписанием договора. Второй — требование заплатить вперёд за «страховку», «разблокировку» или «проверку кредитной истории», хотя деньги вам ещё не перевели.",
    "Третий — сайт без HTTPS или с сертификатом на чужое имя. Четвёртый — договор в мессенджере или по почте без личного кабинета и без возможности скачать документ. Пятый — реквизиты для оплаты на карту физического лица.",
    "Если хотя бы один признак совпал, не продолжайте: сохраните скриншоты и адрес сайта, они понадобятся при обращении в банк или правоохранительные органы."]),
  ("Что делать, если данные уже ушли",
   ["Если вы ввели номер карты и код из SMS на подозрительном сайте, первым делом позвоните в банк и заблокируйте карту — до разбирательств. Затем смените пароль в личном кабинете, если он совпадал с другими сервисами, и включите двухфакторную защиту.",
    "Если данные удостоверения попали к мошенникам, есть смысл написать заявление в полицию и уведомить кредитное бюро. Там же можно поставить отметку о попытке мошеннического оформления, чтобы будущие заявки проверяли внимательнее.",
    "Не платите «за удаление заявки» — это вторая волна того же мошенничества. Ни один кредитор не берёт деньги за отказ от кредита."]),
  ("Чек-лист перед отправкой заявки",
   ["Сверьте юридическое лицо с реестром. Проверьте, что в анкете нет лишних полей: CVV, пароля от банка, кода из SMS. Убедитесь, что сайт на HTTPS, а домен совпадает с официальным. Прочитайте ГЭСВ и полную стоимость. Скачайте договор до подписания и сохраните его в отдельную папку."]),
  ("Где посмотреть подробный разбор",
   ["Пошаговые проверки кредитора и разбор типичных схем собраны на AKKredit.kz в материале про <a href=\"https://akkredit.kz/blog/bezopasnost-onlajn-kreditov/\">безопасность онлайн-кредитов</a>: какие данные запрашивать нельзя, как проверить лицензию и что делать при утечке.",
    "Короткий вывод: безопасность займа определяется двумя решениями — кому вы отправляете данные и какие поля заполняете. Оба решения принимаются до нажатия кнопки «Отправить»."])
 ]
},
{
 "slug": "unexpected-bill-24-hour-decision-checklist-south-africa",
 "lang": "en-ZA", "pub": "Loans247 ZA",
 "title": "An unexpected bill: a 24-hour decision checklist before you borrow",
 "desc": "How to size an unexpected bill, decide whether a short-term loan is the right tool, compare NCR-registered lenders and avoid the first-week traps.",
 "h1": "An unexpected bill: a 24-hour decision checklist before you borrow",
 "blurb": "Size the bill, check the deadline, compare NCR-registered lenders and read the total cost before signing. · loans247za.com",
 "sections": [
  ("Hour one: put a number on the bill",
   ["An unexpected bill feels bigger than it is until you write it down. Start with the exact amount due, the final date the creditor accepts payment, and whether the creditor offers a payment arrangement. Many municipalities, medical practices and utilities will split a bill into two or three instalments if you call before the due date. That call is free and often cheaper than any loan.",
    "Then list what you can pay from this month's income without touching rent, food or transport. The gap between that number and the bill is what you actually need to borrow — not the full bill. Borrowing the full amount when half is already available is the most common way people turn a one-off bill into a three-month problem.",
    "If the gap is small and the due date is more than a week away, a payment arrangement usually beats a loan."]),
  ("Hour two: ask whether a loan is the right tool",
   ["Short-term loans are designed for a gap that closes with the next income. If the gap will not close next month — for example a bill that reflects a permanent drop in income — a short-term loan just moves the problem forward and adds a fee. In that case a debt review or a conversation with the creditor is a better use of the next hour.",
    "If the gap does close next month, compare the total repayment rather than the advertised rate. In South Africa the useful figure is the total cost of credit: the amount borrowed, the interest, the initiation fee and the monthly service fee added together. Two offers with the same headline rate can differ by hundreds of rand once fees are included.",
    "Write both total figures on the same page, for the same amount and the same term. If one lender will not show a total for your exact amount and term, that is a reason to skip it."]),
  ("Hour three: check that the lender is registered",
   ["Every credit provider in South Africa must be registered with the National Credit Regulator. The registration number should appear on the lender's website and in the agreement. A lender that cannot show an NCR number is not a legal credit provider, and a debt owed to it is not something you can safely assume will be enforced fairly.",
    "Check the agreement for the interest rate, the initiation fee, the service fee, the repayment dates and the total amount payable. If the numbers in the agreement differ from the website, stop and ask for a written correction before signing. Verbal promises about a lower rate are not part of the contract.",
    "Never share your bank PIN, the one-time PIN sent by your bank, or a photo of your card with the CVV visible. A legitimate lender needs your account number and proof of income, not access to your banking app."]),
  ("Hour four: compare two lenders and pick the cheaper total",
   ["Apply to one lender at a time. A string of applications in a single afternoon leaves multiple enquiries on your credit report and makes the next lender more cautious, not less. If the first application is declined, ask why before trying the next one.",
    "Check how repayment will land relative to your salary date. A debit order that runs two days before payday is the fastest route to a returned-payment fee from your bank on top of the lender's penalty. Ask whether the first repayment date can be moved to just after your payday.",
    "Read the early-settlement clause too. Some agreements allow early repayment without penalty; others charge the full term's interest. It matters if the bill turns out smaller than expected."]),
  ("Hour five: write the plan down",
   ["Before you sign, write three lines: the total amount you must repay, the date of the first repayment, and where that money will come from. If the third line is vague — for example 'I will make a plan' — you are not ready to borrow yet.",
    "Once the loan is paid, close the facility if the lender offers a revolving limit. A credit line that stays open is convenient, but it is also the easiest way to borrow again for something that is not an emergency."]),
  ("Where to see the full walkthrough",
   ["The full timeline of a real unexpected-bill decision — how the bill was sized, which lender was chosen and why — is written up on Loans247 ZA in the case study on <a href=\"https://loans247za.com/blog/kejsy/case-james-unexpected-bill/\">handling an unexpected bill in 24 hours</a>: the checklist, the fee comparison and the repayment dates that were set.",
    "The short version: size the gap, check the NCR number, compare the total cost, and confirm the repayment date falls after payday before you sign anything."])
 ]
},
]


def render(p):
    secs = []
    for h2, paras in p["sections"]:
        secs.append("<h2>%s</h2>" % html.escape(h2))
        for t in paras:
            secs.append("<p>%s</p>" % t)
    url = BASE + p["slug"] + ".html"
    ld = {
        "@context": "https://schema.org", "@type": "Article", "headline": p["title"],
        "description": p["desc"], "inLanguage": p["lang"],
        "author": {"@type": "Organization", "name": p["pub"]},
        "publisher": {"@type": "Organization", "name": p["pub"]},
        "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": url,
    }
    home = {"AKKredit.kz": "https://akkredit.kz/", "Loans247 ZA": "https://loans247za.com/"}[p["pub"]]
    date_ru = {"ru": "26 декабря 2026", "en-ZA": "26 December 2026"}[p["lang"]]
    note = ("Материал носит информационный характер и не является индивидуальной финансовой рекомендацией. Условия конкретного займа определяет договор с кредитором."
            if p["lang"] == "ru" else
            "General information only, not individual financial advice. The loan agreement with the credit provider sets the actual terms.")
    return """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta name="robots" content="index,follow">
<script type="application/ld+json">%s</script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;color:#1a1a2e;background:#f7f8fa;line-height:1.75}
.wrap{max-width:780px;margin:0 auto;padding:44px 20px 64px}
h1{font-size:30px;line-height:1.25;margin-bottom:18px}
h2{font-size:21px;margin:30px 0 12px}
p{margin-bottom:14px;color:#333}
ul{margin:0 0 16px 22px}li{margin-bottom:8px;color:#333}
a{color:#0b5fd0;text-decoration:none;border-bottom:1px solid #cfe0f7}
a:hover{border-bottom-color:#0b5fd0}
.meta{font-size:13px;color:#7a8394;margin-bottom:26px}
.note{margin-top:38px;padding:16px 18px;background:#fff;border:1px solid #e6e9ef;border-radius:10px;font-size:13px;color:#5b6472}
nav{font-size:14px;margin-bottom:28px}
nav a{margin-right:14px}
</style>
</head>
<body>
<div class="wrap">
<nav><a href="./">Index</a><a href="%s">%s</a></nav>
<h1>%s</h1>
<p class="meta">%s · %s</p>
%s
<div class="note">%s</div>
</div>
</body>
</html>
""" % (p["lang"], html.escape(p["title"]), html.escape(p["desc"]), url,
       json.dumps(ld, ensure_ascii=False), home, p["pub"], html.escape(p["h1"]),
       date_ru, p["pub"], "\n".join(secs), note)


def main():
    idx_path = os.path.join(REPO, "index.html")
    idx = open(idx_path, encoding="utf-8").read()
    sm_path = os.path.join(REPO, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()

    for p in PAGES:
        out = render(p)
        open(os.path.join(REPO, p["slug"] + ".html"), "w", encoding="utf-8").write(out)
        words = len(re.sub(r"<[^>]+>", " ", out).split())
        print("wrote", p["slug"], "words~", words)

    marker = "<p>Матеріали про мікрокредити, реальну ставку, кредитну історію та рекламу в TikTok. Оновлюється.</p>\n"
    items = ""
    for p in PAGES:
        items += ('<div class="item"><h2><a href="%s.html">%s</a></h2><p>%s</p></div>\n'
                  % (p["slug"], html.escape(p["h1"]), html.escape(p["blurb"])))
    assert marker in idx, "index marker not found"
    idx = idx.replace(marker, marker + items, 1)
    open(idx_path, "w", encoding="utf-8").write(idx)

    entries = "".join(
        '  <url><loc>%s%s.html</loc><lastmod>%s</lastmod><priority>0.8</priority></url>\n'
        % (BASE, p["slug"], DATE) for p in PAGES)
    sm = sm.replace("</urlset>", entries + "</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)
    print("index+sitemap updated; sitemap urls:", sm.count("<loc>"))


if __name__ == "__main__":
    main()
