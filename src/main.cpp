#include <iostream>
#include <string>
#include <vector>
#include <cctype>
#include "item.h"
#include "thread_management.h"
#include "config.h"


/**
 * @brief To check whether the input is a number
 *
 * This function checks if the input is a number or not
 *
 * @param s The input string
 */
bool isNumber(std::string s) {
    for (size_t i = 0; i < s.size(); i++)
		if (!isdigit(s[i]))
			return false;
	return true;
}

/**
 * @brief For the first part of question
 *
 * This function creates threads to save objects to "items.json"
 *
 * @param n Number of threads
 */
void doPartOne(int n) {
    int numberOfThreads = n / NumberOfObjectsPerThread;//The NumberOfObjectsPerThread is set in config.h
	std::vector<std::thread> threads;

    ThreadManagement tm("items.json", numberOfThreads);
    tm.createObjects();

}


/**
 * @brief For the second part of question
 *
 * This function creates threads to read objects from jsonFile and then prints the items
 *
 * @param jsonFile The path of json file
 */
void doPartTwo(std::string jsonFile) {
    ThreadManagement tm(jsonFile);
    tm.readObjects();
    tm.printItems();
}

int main() {
	std::string input;
	std::cout << "Enter a number or a string (the path of json file)" << std::endl;
	std::cin >> input;

	if (isNumber(input))
		doPartOne(std::stoi(input));
    else{
        doPartTwo(input);
    }

	return 0;
}
