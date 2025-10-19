#include <iostream>
#include <vector>
#include <string>
#include <stdexcept>  // for std::runtime_error

// Generic Stack template class
template<typename T>
class Stack {
private:
    std::vector<T> data;

public:
    // Push element to stack
    void push(const T& v) {
        data.push_back(v);
    }

    // Pop element from stack
    void pop() {
        if (!data.empty())
            data.pop_back();
        else
            throw std::runtime_error("Cannot pop from empty stack");
    }

    // Return top element
    T top() const {
        if (!data.empty())
            return data.back();
        throw std::runtime_error("Stack is empty");
    }

    // Check if stack is empty
    bool empty() const {
        return data.empty();
    }

    // Get size of stack
    size_t size() const {
        return data.size();
    }
};

// --- short programme ---
int main() {
    try {
        Stack<int> si;
        si.push(10);
        si.push(20);
        std::cout << "Top int: " << si.top() << "\n";
        si.pop();
        std::cout << "Top after pop: " << si.top() << "\n";

        Stack<std::string> ss;
        ss.push("hello");
        ss.push("world");
        std::cout << "Top string: " << ss.top() << "\n";
    }
    catch (const std::exception& e) {
        std::cerr << "Error: " << e.what() << "\n";
    }

    return 0;
}
