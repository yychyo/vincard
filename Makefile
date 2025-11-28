SHELL := /bin/bash
PHONE ?= +7999XXXXXXX
BUILD_DIR := build
SCRIPT := vincard.py
TARGET := $(BUILD_DIR)/vincard_$(PHONE).pdf

.DELETE_ON_ERROR:

.PHONY: all clean help

all: $(TARGET)

$(TARGET): $(SCRIPT)
	@mkdir -p $(BUILD_DIR)
	python3 $(SCRIPT) "$@" "$(PHONE)"
	@echo "Successfully created: $@"

clean:
	rm -rf $(BUILD_DIR)

help:
	@echo "Usage:"
	@echo "  make PHONE='+7999XXXXXXX'"
