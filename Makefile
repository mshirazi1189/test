CXX = g++
CXXFLAGS = -Iinclude -Wall -std=c++17
SRC = ./src/main.cpp ./src/item.cpp ./src/thread_management.cpp
TARGET = ./build/main
OBJ = $(SRC:.cpp=.o)

all:$(TARGET)

$(TARGET):$(OBJ)
	$(CXX) $(CXXFLAGS) -o $@ $^

clean:
	rm -f ./src/*.o $(TARGET)
