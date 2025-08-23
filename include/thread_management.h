#ifndef THREAD_MANAGEMENT_H
#define THREAD_MANAGEMENT_H

#include <vector>
#include <thread>
#include <fstream>
#include "item.h"

/**
 * @class ThreadManagement
 * @brief Manage threads
 *
 * This class manages threads to create and read objects of class Item
 */
class ThreadManagement{
private:
    int _numberOfThreads;
    char _threadName;
    std::vector<std::thread> _threads;
    std::vector<Item> _items;
    std::string _jsonFileName;
    std::fstream _jsonFile;

    std::mutex _fileMutex;
    std::mutex _itemsMutex;

    ///Creates objects of Item class and save them in the json file; each thread executes this function
    void createObjectsOfItem();

    ///Reads objects of Item class from json file; each thread executes this function
    void readObjectsOfItem();

public:
    /**
     * @brief Construct a new ThreadManagement object
     *
     * @param jsonFile The name of jsonFile to save/read objects
     * @param numberOfThreads The number of threads; It's value will read from the json file in case of "read objects", there for in such case, initially, it's value is set to zero.
     */
    ThreadManagement(std::string jsonFile, int numberOfThreads=0);

    ///Create threads; each thread executes createObjectsOfItem
    void createObjects();

    ///Create threads; each thread executes readObjectsOfItem
    void readObjects();

    ///Print all items
    void printItems();
};

#endif
