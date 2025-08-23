#ifndef ITEM_H
#define ITEM_H

#include <string>
#include <mutex>

/**
 * @class Item
 * @brief Represents an item with an id and name.
 *
 * This class stores the id and name of an item
 */

class Item {
private:
	int _id;
	std::string _name;
    static std::mutex _savemutex;

public:
	Item(int id, std::string name);

    /**
     * @brief Saves item in json format
     *
     * @param fileName The name of json file
     */
    void saveJson(std::string fileName);

    ///show item in output as id=_id, name=_name
    void print();
};

#endif
