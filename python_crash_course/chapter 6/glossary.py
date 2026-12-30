glossary = {
    'inheritance': 'a feature that allows a class to acquire properties and methods of another class.',
    'polymorphism': 'a feature that allows objects of different types to be treated as instances of the same type through a common interface.',
    'encapsulation': 'a feature that bundles the data and methods that operate on that data within a single unit.',
    'composition': 'a feature that allows a class to contain instances of other classes as members.',
    'interface': 'a contract that defines a set of methods that a class must implement.',
    'abstraction': 'a feature that allows a class to hide the implementation details of its methods from the user.'
}


for term, definition in glossary.items():
    print(f"{term.title()}: {definition}")