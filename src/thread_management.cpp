#include <thread>
#include <string>
#include <mutex>
#include <iostream>
#include <fstream>
#include "item.h"
#include "thread_management.h"
#include "config.h"
#include <nlohmann/json.hpp>

using json = nlohmann::json;

ThreadManagement::ThreadManagement(std::string jsonFileName, int numberOfThreads){
    _jsonFileName = jsonFileName;
    _numberOfThreads = numberOfThreads;
}


void ThreadManagement::createObjectsOfItem(){
    for (int i = 0; i < NumberOfObjectsPerThread; i++) {
        std::string name = std::string(1, _threadName) + "-" + std::to_string(i + 1);
        Item item(i + 1, name);
        item.saveJson(_jsonFileName);
    }
}

void ThreadManagement::readObjectsOfItem(){
    if(_jsonFile.is_open()){
        for (int i = 0; i < NumberOfObjectsPerThread; i++) {
            std::string line;
            {
                std::lock_guard<std::mutex> lock(_fileMutex);//to ensure that the line is read by the thread completely.
                if (!std::getline(_jsonFile, line)) {
                    break;
                }
            }

            try {
                if (!line.empty() && line.find('{') != std::string::npos) {
                    auto j = json::parse(line);
                    Item item(j["_id"], j["_name"]);
                    {
                        std::lock_guard<std::mutex> lock(_itemsMutex);//to ensure that the item has been saved in items.
                        _items.push_back(item);
                    }
                }
            } catch (const json::parse_error& e) {
                std::cerr << "Parse error: " << e.what() << " | Line: " << line << std::endl;
            }
        }
    }
    else {
        std::cerr<<"Cannot open json file"<<std::endl;
    }
}

void ThreadManagement::createObjects(){
    _jsonFile.open(_jsonFileName, std::ios::out);
    if(_jsonFile.is_open()){
        _jsonFile<<_numberOfThreads*NumberOfObjectsPerThread<<std::endl;//Saves total number of items
        _jsonFile.close();
    }
    else{
        std::cerr<<"Cannot open json file"<<std::endl;
        return;
    }

    for (int i = 0; i < _numberOfThreads; i++) {
        _threadName = 'a' + i;
        _threads.push_back(std::thread(&ThreadManagement::createObjectsOfItem, this));
    }

    for (auto& t : _threads)
        t.join();
}

void ThreadManagement::readObjects(){
    _jsonFile.open(_jsonFileName, std::ios::in);
    if(_jsonFile.is_open()){
        std::string line;
        std::getline(_jsonFile, line);//reads total number of items from file
        _numberOfThreads = std::stoi(line)/NumberOfObjectsPerThread;//computes the number of threads
    }
    else{
        std::cerr<<"Cannot open json file"<<std::endl;
        return;
    }

    for (int i = 0; i < _numberOfThreads; i++)
        _threads.push_back(std::thread(&ThreadManagement::readObjectsOfItem, this));

    for (auto& t : _threads)
        t.join();

    _jsonFile.close();

}

void ThreadManagement::printItems(){
    for (auto& item : _items)
        item.print();
}
