#include <string>
#include <fstream>
#include <mutex>
#include <iostream>
#include "item.h"

#include <nlohmann/json.hpp>

using json = nlohmann::json;

std::mutex Item::_savemutex;

Item::Item(int id, std::string name) {
	_id = id;
	_name = name;
}

void Item::saveJson(std::string fileName) {
    std::lock_guard<std::mutex> lock(_savemutex);

    json j;
    j["_id"] = _id;
    j["_name"] = _name;
	std::ofstream jsonFile(fileName, std::ios::app);
	if (jsonFile.is_open()) {
        jsonFile << j.dump() << std::endl;
	}
    else{
        std::cerr<<"Error in openning the json file"<<std::endl;
    }
	jsonFile.close();
}

void Item::print(){
    std::lock_guard<std::mutex> lock(_savemutex);
    std::cout<<"id="<<_id<<", name="<<_name<<std::endl;
}

