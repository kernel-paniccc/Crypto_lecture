# Task 3. Решение

Выполните из каталога своего варианта (`openssl/Tasks/task3/9` или `openssl/Tasks/task3/10`):

```bash
openssl pkcs12 -info -noout -in final.p12 -passin pass:october
openssl pkcs12 -in final.p12 -nocerts -out final.key -passin pass:october -passout pass:october
openssl smime -decrypt -inform DER -in msg_enc.txt -inkey final.key -passin pass:october -out decrypted_msg.txt
cat decrypted_msg.txt
```

В выводе первой команды запись `Certificate bag` обозначает сертификат, а `Shrouded Keybag` — зашифрованный закрытый ключ. Ключ `-nocerts` ограничивает экспорт закрытым ключом. По умолчанию OpenSSL шифрует экспортируемый PEM-ключ паролем из `-passout`. При расшифровке письма OpenSSL использует этот пароль для чтения ключа.

## Ответы

- 9 класс — `FLAG{1a5d0efb3f7f22f3da9f}`
- 10 класс — `FLAG{fc8a660e5b0fb0fba00c}`
