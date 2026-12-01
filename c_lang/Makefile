CC = gcc
CFLAGS = -Wall -Wextra -g
TARGET = a.out
SRCS = main.c file1.c
HDRS = file1.h

all: $(TARGET)

$(TARGET): $(SRCS) $(HDRS)
	$(CC) $(CFLAGS) $(SRCS) -o $(TARGET)

clean:
	rm -f $(TARGET) *~
