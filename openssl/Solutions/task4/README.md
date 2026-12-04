# Task 4. Решение

Выполните команды в новой папке. Для корневого ключа задайте пароль и вводите его при последующих запросах OpenSSL.

```bash
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -aes-128-cbc -out rootCA.key
openssl req -x509 -new -key rootCA.key -sha256 -days 365 -subj '/CN=Lecture Root CA' -out rootCA.crt
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out campus.test.key
openssl req -new -key campus.test.key -subj '/CN=campus.test' -out campus.test.csr
openssl x509 -req -in campus.test.csr -CA rootCA.crt -CAkey rootCA.key -CAcreateserial -days 365 -sha256 -out campus.test.crt
openssl verify -CAfile rootCA.crt campus.test.crt
```

Ожидаемый результат последней команды — `campus.test.crt: OK`.
