from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    req = request.get_json(force=True)
    intent = req['queryResult']['intent']['displayName']
    user_message = req['queryResult'].get('queryText', '')

    #  Главное меню
    if intent in ["Greeting", "Go_Back"]:
        payload = {
            "telegram": {
                "text": "Главное меню:",
                "reply_markup": {
                    "keyboard": [
                        [{"text": "Проблемы со входом"}],
                        [{"text": "Ошибка в работе"}],
                        [{"text": "Частые вопросы"}],
                        [{"text": "Связаться с поддержкой"}]
                    ],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Главное меню:"

    #  Частые вопросы
    elif intent == "Частые_вопросы":
        payload = {
            "telegram": {
                "text": "Выберите категорию:",
                "reply_markup": {
                    "keyboard": [
                        [{"text": "Вход в систему"}],
                        [{"text": "Ошибка"}],
                        [{"text": "Инструкция"}],
                        [{"text": "Другое"}],
                        [{"text": "Назад"}]
                    ],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Выберите категорию:"

    #  Проблемы со входом
    elif intent == "Проблемы_со_входом":
        payload = {
            "telegram": {
                "text": "Выберите проблему со входом:",
                "reply_markup": {
                    "keyboard": [
                        [{"text": "Забыл пароль"}],
                        [{"text": "Ошибка входа"}],
                        [{"text": "Аккаунт заблокирован"}],
                        [{"text": "Назад"}]
                    ],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Выберите проблему со входом:"

    #  Ошибка в работе
    elif intent == "Ошибка_в_работе":
        payload = {
            "telegram": {
                "text": "Выберите тип ошибки:",
                "reply_markup": {
                    "keyboard": [
                        [{"text": "Не открывается"}],
                        [{"text": "Зависает"}],
                        [{"text": "Ошибка при действии"}],
                        [{"text": "Назад"}]
                    ],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Выберите тип ошибки:"

    # Связаться с поддержкой
    elif intent == "Связаться_с_поддержкой":
        payload = {
            "telegram": {
                "text": "Выберите способ связи:",
                "reply_markup": {
                    "keyboard": [
                        [{"text": "Создать заявку"}],
                        [{"text": "Позвонить в поддержку"}],
                        [{"text": "Написать в чат"}],
                        [{"text": "Назад"}]
                    ],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Выберите способ связи:"

    #Пример обработки подменю
    elif intent == "Забыл_пароль":
        payload = {
            "telegram": {
                "text": "Чтобы восстановить пароль, воспользуйтесь ссылкой 'Забыли пароль?' или обратитесь в поддержку.",
                "reply_markup": {
                    "keyboard": [[{"text": "Назад"}]],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Инструкция по восстановлению пароля:"

    elif intent == "Ошибка_входа":
        payload = {
            "telegram": {
                "text": "Ошибка входа может быть вызвана некорректным логином или паролем. Проверьте данные и попробуйте снова.",
                "reply_markup": {
                    "keyboard": [[{"text": "Назад"}]],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Ошибка входа:"

    elif intent == "Аккаунт_заблокирован":
        payload = {
            "telegram": {
                "text": "Ваш аккаунт заблокирован. Свяжитесь с поддержкой для разблокировки.",
                "reply_markup": {
                    "keyboard": [[{"text": "Назад"}]],
                    "one_time_keyboard": True,
                    "resize_keyboard": True
                }
            }
        }
        response_text = "Аккаунт заблокирован:"

    #Fallback
    else:
        payload = None
        response_text = "Извините, я пока не знаю, как ответить на это."

    #Отправка ответа
    if payload:
        return jsonify({
            "fulfillmentText": response_text,
            "payload": payload
        })
    else:
        return jsonify({
            "fulfillmentText": response_text
        })


if __name__ == '__main__':
    app.run(port=5000, debug=True)


