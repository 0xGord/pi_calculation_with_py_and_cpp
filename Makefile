# Компиляторы и флаги
CXX = g++
MPICXX = mpicxx
CXXFLAGS = -O3
OMPFLAGS = -fopenmp

# Директории
CPP_DIR = cpp
BIN_DIR = bin

# Исходные файлы
OMP_SRC = $(CPP_DIR)/pi_omp.cpp
MPI_SRC = $(CPP_DIR)/pi_mpi.cpp

# Исполняемые файлы
OMP_EXE = $(BIN_DIR)/pi_omp
MPI_EXE = $(BIN_DIR)/pi_mpi

# Цель по умолчанию
all: $(BIN_DIR) $(OMP_EXE) $(MPI_EXE)

# Создание директории для бинарников
$(BIN_DIR):
	mkdir -p $(BIN_DIR)

# Компиляция OpenMP версии
$(OMP_EXE): $(OMP_SRC)
	$(CXX) $(CXXFLAGS) $(OMPFLAGS) $< -o $@

# Компиляция MPI версии
$(MPI_EXE): $(MPI_SRC)
	$(MPICXX) $(CXXFLAGS) $< -o $@

# Очистка
clean:
	rm -rf $(BIN_DIR)

# Полная очистка (включая результаты)
distclean: clean
	rm -f results.csv

.PHONY: all clean distclean