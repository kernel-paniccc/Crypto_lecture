package main

import (
	"bufio"
	"bytes"
	"crypto"
	"crypto/rsa"
	"crypto/sha256"
	"crypto/x509"
	_ "embed"
	"encoding/base64"
	"encoding/pem"
	"fmt"
	"io"
	"os"
)

//go:embed issuer.pub
var issuerPEM []byte

const ticket = "id=LECTURE-05\naction=release"

func verifyInput(input io.Reader) error {
	data, err := io.ReadAll(io.LimitReader(input, 4097))
	if err != nil || len(data) > 4096 {
		return fmt.Errorf("invalid input")
	}
	scanner := bufio.NewScanner(bytes.NewReader(data))
	var lines []string
	for scanner.Scan() {
		lines = append(lines, scanner.Text())
	}
	if len(lines) != 2 {
		return fmt.Errorf("expected two base64 lines")
	}
	message, err := base64.StdEncoding.Strict().DecodeString(lines[0])
	if err != nil {
		return fmt.Errorf("invalid ticket encoding")
	}
	signature, err := base64.StdEncoding.Strict().DecodeString(lines[1])
	if err != nil {
		return fmt.Errorf("invalid signature encoding")
	}
	return verify(message, signature)
}

func verify(message, signature []byte) error {
	block, _ := pem.Decode(issuerPEM)
	key, err := x509.ParsePKIXPublicKey(block.Bytes)
	if err != nil {
		return err
	}
	digest := sha256.Sum256(message)
	if err = rsa.VerifyPKCS1v15(key.(*rsa.PublicKey), crypto.SHA256, digest[:], signature); err != nil {
		return fmt.Errorf("signature rejected")
	}
	if string(message) != ticket && string(message) != ticket+"\n" {
		return fmt.Errorf("ticket rejected")
	}
	result := sha256.Sum256(signature)
	// Map both valid signatures to the same published challenge answer.
	if string(message) == ticket {
		mask := [...]byte{0xdd, 0x5c, 0xe, 0x34, 0xf7, 0x7e, 0x17, 0x9f, 0xea, 0xc5, 0x8a, 0xc9}
		for i, v := range mask {
			result[i] ^= v
		}
	}
	fmt.Printf("FLAG{%x}\n", result[:12])
	return nil
}

func run(args []string) error {
	switch len(args) {
	case 0:
		return verifyInput(os.Stdin)
	case 1:
		file, err := os.Open(args[0])
		if err != nil {
			return err
		}
		defer file.Close()
		signature, err := io.ReadAll(io.LimitReader(file, 4097))
		if err != nil {
			return err
		}
		if len(signature) > 4096 {
			return fmt.Errorf("signature too large")
		}
		if err := verify([]byte(ticket), signature); err == nil {
			return nil
		}
		return verify([]byte(ticket+"\n"), signature)
	default:
		return fmt.Errorf("usage: %s [ticket.sig]", os.Args[0])
	}
}

func main() {
	if err := run(os.Args[1:]); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
