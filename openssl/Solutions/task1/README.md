# Task 1. Решение

Из каталога `openssl/Tasks/task1` выполните команду:

```bash
openssl pkeyutl -decrypt -inkey public/alice_private_9.pem -in public/secret_9.txt.enc
```

При запросе пароля введите `!koedoe`. OpenSSL откроет закрытый ключ RSA и расшифрует свиток. В тексте сообщения находится флаг `vsosh{Hruhrutown_49_51_32N_25_11_06E}`.
