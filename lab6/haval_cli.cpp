#include "vendor/haval.hpp"

#include <iomanip>
#include <iostream>

int main() {
    const std::string digest = haval::haval<4, 256>::hash(std::cin);
    if (std::cin.bad()) {
        std::cerr << "Could not read message bytes\n";
        return 1;
    }
    for (unsigned char byte : digest) {
        std::cout << std::hex << std::setfill('0') << std::setw(2)
                  << static_cast<unsigned int>(byte);
    }
    std::cout << '\n';
}
