# Student - Professor Class Diagram GUI

A simple desktop GUI built with Python and `tkinter` based on the Student–Professor class diagram.

## Class Diagram

```mermaid
classDiagram
    class Person {
        +int age
        +get_age() int
    }

    class Student {
        +str id
        +get_gpa() float
    }

    class Professor {
        +str title
        +teach() None
    }

    Person <|-- Student
    Person <|-- Professor
    Student "1..*" -- "1..*" Professor
