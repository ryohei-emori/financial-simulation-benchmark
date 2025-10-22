CXX = g++
CXXFLAGS = -std=c++17 -O3 -march=native -ffast-math -funroll-loops -Wall
BASIC_FLAGS = -std=c++17 -O0 -Wall

TARGET = financial_simulation
BASIC_TARGET = financial_simulation_basic
SOURCE = financial_simulation.cpp
BASIC_SOURCE = financial_simulation_basic.cpp

.PHONY: all optimized basic clean

all: optimized

optimized: $(TARGET)

basic: $(BASIC_TARGET)

$(TARGET): $(SOURCE)
	$(CXX) $(CXXFLAGS) -o $(TARGET) $(SOURCE)

$(BASIC_TARGET): $(BASIC_SOURCE)
	$(CXX) $(BASIC_FLAGS) -o $(BASIC_TARGET) $(BASIC_SOURCE)

clean:
	rm -f $(TARGET) $(BASIC_TARGET)

run: $(TARGET)
	./$(TARGET)

run-basic: $(BASIC_TARGET)
	./$(BASIC_TARGET)