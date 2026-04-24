#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using namespace std;

namespace std {
    template <>
    struct hash<Module> {
        std::size_t operator()(const Module& obj) const noexcept {
            return std::hash<std::string>{}(obj.Name);
        }
    };
}

class Module
{
public:
	string Name;
	vector<Module*> Destinations;

	Module(vector<Module*> Destinations)
	{
		this.Destinations = Destinations;
	}

	bool operator==(const Module& Other) const
	{
		return Name == Other.Name;
	}

	virtual void ReceiveSignal(bool Type, const Module* Sender)
	{
	}

	void Broadcast(bool Type)
	{
		for(const Module* dest : Destinations)
		{
			dest->ReceiveSignal(Type);
		}
	}
}

class FlipFlop : public Module
{
public:
	bool IsOn = false;

	final void ReceiveSignal(bool Type, Module* Sender) override
	{
		if(!Type)
		{
			IsOn = !IsOn;
			Broadcast(IsOn);
		}
	}
}

class Conjunction : public Module
{
public:
	unordered_map<Module, bool> Memory;

	void InitMemory(vector<Module*> InModules)
	{
		for(Module* mod : InModules)
		{
			Memory.insert({mod, false});
		}
	}

	void ReceiveSignal(bool Type, Module* Sender)
	{
		
	}
}

int main(int argc, char** argv)
{
}
