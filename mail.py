import smtplib
import os
from dotenv import load_dotenv


load_dotenv()
letter_template = """\
From: {sender_email}
To: {recipient_email}
Subject: Приглашение!
Content-Type: text/plain; charset="UTF-8";
\n
Привет, %friend_name%! %my_name% приглашает тебя на сайт %website%!\n
%website% — это новая версия онлайн-курса по программированию.
Изучаем Python и не только. Решаем задачи. Получаем ревью от преподавателя.\n
Как будет проходить ваше обучение на %website%?\n
→ Попрактикуешься на реальных кейсах.
Задачи от тимлидов со стажем от 10 лет в программировании.
→ Будешь учиться без стресса и бессонных ночей.
Задачи не «сгорят» и не уйдут к другому. Занимайся в удобное время и ровно столько, сколько можешь.
→ Подготовишь крепкое резюме.
Все проекты — они же решение наших задачек — можно разместить на твоём GitHub. Работодатели такое оценят.\n
Регистрируйся → %website% 
На курсы, которые еще не вышли, можно подписаться и получить уведомление о релизе сразу на имейл."""
website_name = 'https://dvmn.org/profession-ref-program/malinkanadejda/VKuaC/'
friend_name = 'Саша'
my_name = 'Надя Малинкина'
sender_email = 'nadeshdamalinkina@yandex.com'
recipient_email = 'nadeshdamalinkina@yandex.com'
user = os.getenv("USER")
password = os.getenv("PASSWORD")
letter = letter_template.replace('%website%', website_name).replace('%friend_name%', friend_name).replace('%my_name%', my_name)
letter = letter.format(sender_email=sender_email, recipient_email=recipient_email)
letter = letter.encode('UTF-8')
server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.login(user, password)
server.sendmail(sender_email, recipient_email, letter)
server.quit()

