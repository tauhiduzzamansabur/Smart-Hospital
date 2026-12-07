# ============================================================
# SMART HOSPITAL PATIENT & APPOINTMENT MANAGEMENT SYSTEM
# Data Structure Lab Assignment
# Part 1: Patient, Appointment, Linked List, Queue, Priority Queue
# ============================================================


# ============================================================
# Patient Class
# ============================================================

class Patient:

    def __init__(self, patient_id, name, age, gender, disease,
                 priority="Normal", doctor_id=None):

        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease
        self.priority = priority
        self.doctor_id = doctor_id
        self.appointments = []


    def display(self):

        print("\n-----------------------------")
        print("Patient ID :", self.patient_id)
        print("Name       :", self.name)
        print("Age        :", self.age)
        print("Gender     :", self.gender)
        print("Disease    :", self.disease)
        print("Priority   :", self.priority)
        print("Doctor ID  :", self.doctor_id)
        print("-----------------------------")



# ============================================================
# Appointment Class
# ============================================================

class Appointment:


    def __init__(self, appointment_id, patient,
                 doctor_id, appointment_time,
                 consultation_fee):

        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor_id = doctor_id
        self.appointment_time = appointment_time
        self.consultation_fee = consultation_fee
        self.status = "Active"



    def display(self):

        print("\n-----------------------------")
        print("Appointment ID :", self.appointment_id)
        print("Patient ID     :", self.patient.patient_id)
        print("Patient Name   :", self.patient.name)
        print("Doctor ID      :", self.doctor_id)
        print("Time           :", self.appointment_time)
        print("Fee            :", self.consultation_fee)
        print("Status         :", self.status)
        print("-----------------------------")



# ============================================================
# Linked List Node
# Used for:
# Active Patient Records
# Historical/Cancellation Records
# ============================================================

class Node:


    def __init__(self, data):

        self.data = data
        self.next = None



# ============================================================
# Linked List Implementation
# ============================================================

class LinkedList:


    def __init__(self):

        self.head = None



    # Insert new record

    def insert(self, data):

        new_node = Node(data)


        if self.head is None:

            self.head = new_node

        else:

            current = self.head

            while current.next:

                current = current.next


            current.next = new_node



    # Remove record

    def remove(self, key):

        current = self.head
        previous = None


        while current:


            if current.data.patient_id == key:


                if previous:

                    previous.next = current.next

                else:

                    self.head = current.next


                return current.data



            previous = current
            current = current.next


        return None



    # Display linked list


    def display(self):

        current = self.head


        if current is None:

            print("No records available")

            return



        while current:

            current.data.display()

            current = current.next




    # Convert linked list to array

    def to_array(self):

        arr = []

        current = self.head


        while current:

            arr.append(current.data)

            current = current.next


        return arr



# ============================================================
# Normal Patient Queue
# FIFO Queue Implementation
# ============================================================


class PatientQueue:


    def __init__(self):

        self.queue = []



    # Add patient

    def enqueue(self, patient):

        self.queue.append(patient)

        print(
            patient.name,
            "added to normal waiting queue"
        )



    # Remove patient


    def dequeue(self):


        if len(self.queue)==0:

            return None


        return self.queue.pop(0)



    # Display queue


    def display(self):


        if not self.queue:

            print("Queue is empty")

            return


        print("\nNormal Waiting Queue")

        for patient in self.queue:

            print(
                patient.patient_id,
                "-",
                patient.name
            )



# ============================================================
# Emergency Priority Queue
# Lower priority number = Higher importance
# ============================================================


class EmergencyQueue:


    def __init__(self):

        self.queue = []



    def insert(self, patient, priority):


        patient.priority = priority


        self.queue.append(patient)


        self.queue.sort(
            key=lambda x:x.priority
        )


        print(
            "Emergency patient added:",
            patient.name
        )



    def remove(self):


        if len(self.queue)==0:

            return None


        return self.queue.pop(0)



    def display(self):


        if not self.queue:

            print("No emergency patients")

            return



        print("\nEmergency Queue")


        for p in self.queue:


            print(
                "Priority:",
                p.priority,
                "|",
                p.name
            )



# ============================================================
# Testing Part 1
# ============================================================


if __name__ == "__main__":


    print(
        "SMART HOSPITAL SYSTEM - PART 1 TEST"
    )


    # Create patients

    p1 = Patient(
        101,
        "Rahim",
        35,
        "Male",
        "Fever"
    )


    p2 = Patient(
        102,
        "Karim",
        50,
        "Male",
        "Heart Problem"
    )


    p3 = Patient(
        103,
        "Sadia",
        25,
        "Female",
        "Cold"
    )



    # Linked List Test

    patients = LinkedList()


    patients.insert(p1)
    patients.insert(p2)
    patients.insert(p3)


    print("\nACTIVE PATIENT LIST")

    patients.display()



    # Normal Queue Test


    normal_queue = PatientQueue()


    normal_queue.enqueue(p1)
    normal_queue.enqueue(p3)


    normal_queue.display()



    # Emergency Queue Test


    emergency = EmergencyQueue()


    emergency.insert(p2,1)


    emergency.display()



    served = emergency.remove()


    print(
        "\nEmergency patient served:",
        served.name
    )

# ============================================================
# PART 2
# Stack Undo/Redo
# Binary Search Tree
# Historical AVL Tree
# ============================================================



# ============================================================
# STACK CLASS
# Used for Undo and Redo Operations
# ============================================================


class Stack:


    def __init__(self):

        self.items = []



    def push(self, operation):

        self.items.append(operation)



    def pop(self):

        if len(self.items)==0:

            return None

        return self.items.pop()



    def is_empty(self):

        return len(self.items)==0



    def display(self):

        if self.is_empty():

            print("Stack Empty")

            return


        for item in reversed(self.items):

            print(item)




# ============================================================
# UNDO REDO MANAGEMENT SYSTEM
# ============================================================


class UndoRedoSystem:


    def __init__(self):

        self.undo_stack = Stack()

        self.redo_stack = Stack()



    def add_operation(self, operation):

        self.undo_stack.push(operation)

        self.redo_stack = Stack()



    def undo(self):


        operation = self.undo_stack.pop()


        if operation:


            self.redo_stack.push(operation)


            print(
                "Undo:",
                operation
            )


        else:

            print("Nothing to undo")



    def redo(self):


        operation = self.redo_stack.pop()


        if operation:


            self.undo_stack.push(operation)


            print(
                "Redo:",
                operation
            )


        else:

            print("Nothing to redo")




# ============================================================
# BINARY SEARCH TREE
# Patient Database
# Searching by Patient ID
# ============================================================



class BSTNode:


    def __init__(self, patient):

        self.patient = patient

        self.left = None

        self.right = None




class PatientBST:


    def __init__(self):

        self.root = None




    # Insert patient


    def insert(self, patient):


        self.root = self._insert(
            self.root,
            patient
        )




    def _insert(self, root, patient):


        if root is None:

            return BSTNode(patient)



        if patient.patient_id < root.patient.patient_id:


            root.left = self._insert(
                root.left,
                patient
            )



        else:


            root.right = self._insert(
                root.right,
                patient
            )



        return root





    # Search Patient


    def search(self, patient_id):


        return self._search(
            self.root,
            patient_id
        )




    def _search(self, root, patient_id):


        if root is None:

            return None



        if root.patient.patient_id == patient_id:

            return root.patient



        if patient_id < root.patient.patient_id:


            return self._search(
                root.left,
                patient_id
            )


        else:


            return self._search(
                root.right,
                patient_id
            )




    # Delete Patient


    def delete(self, patient_id):

        self.root = self._delete(
            self.root,
            patient_id
        )




    def _delete(self, root, patient_id):


        if root is None:

            return None



        if patient_id < root.patient.patient_id:


            root.left = self._delete(
                root.left,
                patient_id
            )



        elif patient_id > root.patient.patient_id:


            root.right = self._delete(
                root.right,
                patient_id
            )



        else:



            if root.left is None:

                return root.right



            elif root.right is None:

                return root.left



            successor = self.minimum(
                root.right
            )


            root.patient = successor.patient


            root.right = self._delete(
                root.right,
                successor.patient.patient_id
            )



        return root




    def minimum(self, root):


        while root.left:

            root = root.left


        return root




    # Display BST


    def inorder(self):

        result=[]

        self._inorder(
            self.root,
            result
        )

        return result



    def _inorder(self, root,result):


        if root:


            self._inorder(
                root.left,
                result
            )


            result.append(
                root.patient
            )


            self._inorder(
                root.right,
                result
            )




# ============================================================
# AVL TREE
# Historical Cancelled Records
# Balanced Tree for Faster Retrieval
# ============================================================



class AVLNode:


    def __init__(self, appointment):

        self.appointment = appointment

        self.left=None

        self.right=None

        self.height=1





class HistoricalAVL:


    def __init__(self):

        self.root=None




    def height(self,node):

        if node is None:

            return 0

        return node.height




    def update_height(self,node):

        node.height = 1 + max(
            self.height(node.left),
            self.height(node.right)
        )





    def balance_factor(self,node):

        return (
            self.height(node.left)
            -
            self.height(node.right)
        )





    # Right rotation


    def right_rotate(self,y):


        x=y.left

        t=x.right


        x.right=y

        y.left=t



        self.update_height(y)

        self.update_height(x)


        return x




    # Left rotation


    def left_rotate(self,x):


        y=x.right

        t=y.left



        y.left=x

        x.right=t



        self.update_height(x)

        self.update_height(y)


        return y




    # Insert Historical Appointment


    def insert(self,appointment):


        self.root = self._insert(
            self.root,
            appointment
        )





    def _insert(self,node,appointment):


        if node is None:

            return AVLNode(
                appointment
            )



        if appointment.appointment_id < node.appointment.appointment_id:


            node.left = self._insert(
                node.left,
                appointment
            )


        else:


            node.right = self._insert(
                node.right,
                appointment
            )



        self.update_height(node)



        balance = self.balance_factor(node)



        # Left Left

        if balance > 1 and appointment.appointment_id < node.left.appointment.appointment_id:

            return self.right_rotate(node)



        # Right Right

        if balance < -1 and appointment.appointment_id > node.right.appointment.appointment_id:

            return self.left_rotate(node)



        # Left Right

        if balance > 1 and appointment.appointment_id > node.left.appointment.appointment_id:


            node.left = self.left_rotate(
                node.left
            )

            return self.right_rotate(node)




        # Right Left

        if balance < -1 and appointment.appointment_id < node.right.appointment.appointment_id:


            node.right = self.right_rotate(
                node.right
            )

            return self.left_rotate(node)



        return node





    # Search historical appointment


    def search(self,appointment_id):


        current=self.root


        while current:


            if current.appointment.appointment_id == appointment_id:

                return current.appointment



            elif appointment_id < current.appointment.appointment_id:

                current=current.left



            else:

                current=current.right



        return None




# ============================================================
# TEST PART 2
# ============================================================


if __name__=="__main__":


    print("\n\nPART 2 TEST")



    # Undo Redo Test


    history = UndoRedoSystem()


    history.add_operation(
        "Registered Patient 101"
    )


    history.add_operation(
        "Booked Appointment 5001"
    )


    history.undo()

    history.redo()



    # BST Test


    tree = PatientBST()


    p1=Patient(
        101,
        "Rahim",
        35,
        "Male",
        "Fever"
    )


    p2=Patient(
        102,
        "Karim",
        50,
        "Male",
        "Heart Disease"
    )



    tree.insert(p1)

    tree.insert(p2)



    result = tree.search(102)


    print("\nBST Search Result:")

    result.display()



    # AVL Historical Test


    appointment = Appointment(
        5001,
        p1,
        "D101",
        "10:00 AM",
        500
    )



    historical = HistoricalAVL()


    historical.insert(
        appointment
    )



    found = historical.search(
        5001
    )



    print(
        "\nHistorical Search:"
    )


    found.display()

# ============================================================
# PART 3
# Sorting Algorithms
# Searching Algorithms
# Performance Analysis
# ============================================================


import time
import random



# ============================================================
# SORTING ALGORITHMS
# ============================================================


class SortingAlgorithms:



    # --------------------------------------------------------
    # Bubble Sort
    # Time Complexity: O(n^2)
    # --------------------------------------------------------

    @staticmethod
    def bubble_sort(data, key):


        arr = data.copy()


        n = len(arr)


        for i in range(n):

            for j in range(0, n-i-1):


                if key(arr[j]) > key(arr[j+1]):


                    arr[j], arr[j+1] = (
                        arr[j+1],
                        arr[j]
                    )


        return arr




    # --------------------------------------------------------
    # Merge Sort
    # Time Complexity: O(n log n)
    # --------------------------------------------------------


    @staticmethod
    def merge_sort(data, key):


        if len(data)<=1:

            return data



        middle = len(data)//2


        left = SortingAlgorithms.merge_sort(
            data[:middle],
            key
        )


        right = SortingAlgorithms.merge_sort(
            data[middle:],
            key
        )


        return SortingAlgorithms.merge(
            left,
            right,
            key
        )





    @staticmethod
    def merge(left,right,key):


        result=[]


        i=0
        j=0



        while i<len(left) and j<len(right):


            if key(left[i]) <= key(right[j]):


                result.append(left[i])

                i+=1


            else:


                result.append(right[j])

                j+=1




        result.extend(left[i:])

        result.extend(right[j:])


        return result





# ============================================================
# SEARCHING ALGORITHMS
# ============================================================


class SearchingAlgorithms:



    # --------------------------------------------------------
    # Linear Search
    # Complexity O(n)
    # --------------------------------------------------------


    @staticmethod
    def linear_search(array, patient_id):


        for patient in array:


            if patient.patient_id == patient_id:

                return patient



        return None




    # --------------------------------------------------------
    # Array Binary Search
    # Complexity O(log n)
    # --------------------------------------------------------


    @staticmethod
    def binary_search(array, patient_id):


        left=0

        right=len(array)-1



        while left<=right:


            mid=(left+right)//2



            if array[mid].patient_id == patient_id:

                return array[mid]



            elif array[mid].patient_id < patient_id:


                left=mid+1



            else:


                right=mid-1




        return None





# ============================================================
# PERFORMANCE ANALYZER
# Tests:
# 100 Patients
# 1000 Patients
# 5000 Patients
# 10000 Patients
# ============================================================



class PerformanceAnalyzer:



    def generate_patients(number):


        patients=[]



        for i in range(number):


            patient=Patient(

                i+1,

                "Patient_"+str(i+1),

                random.randint(1,80),

                "Male",

                "General Disease",

                "Normal",

                "D"+str(random.randint(1,50))

            )


            patients.append(patient)



        return patients





    @staticmethod
    def test_search(patients):


        search_id = len(patients)//2



        # Linear Search Time


        start=time.time()


        SearchingAlgorithms.linear_search(
            patients,
            search_id
        )


        linear_time=time.time()-start





        # Binary Search Time


        sorted_array = SortingAlgorithms.merge_sort(

            patients,

            lambda x:x.patient_id

        )



        start=time.time()


        SearchingAlgorithms.binary_search(

            sorted_array,

            search_id

        )


        binary_time=time.time()-start




        return linear_time,binary_time





    @staticmethod
    def test_sort(patients):


        start=time.time()


        SortingAlgorithms.bubble_sort(

            patients,

            lambda x:x.age

        )


        bubble_time=time.time()-start





        start=time.time()


        SortingAlgorithms.merge_sort(

            patients,

            lambda x:x.age

        )


        merge_time=time.time()-start



        return bubble_time,merge_time





    @staticmethod
    def run_analysis(self):
    print("\n========== PERFORMANCE ANALYSIS ==========")
    print("Patients | Linear Search | Binary Search | Bubble Sort | Merge Sort")
    print("-" * 75)

    # Required dataset sizes
    sizes = [100, 1000, 5000, 10000]

    for size in sizes:
        patients = self.generate_patients(size)

        # Linear Search
        start = time.perf_counter()
        self.test_search(patients)
        linear_time = time.perf_counter() - start

        # Binary Search
        start = time.perf_counter()
        self.test_binary_search(patients)
        binary_time = time.perf_counter() - start

        # Bubble Sort
        start = time.perf_counter()
        SortingAlgorithms.bubble_sort(
            patients.copy(),
            key=lambda x: x.patient_id
        )
        bubble_time = time.perf_counter() - start

        # Merge Sort
        start = time.perf_counter()
        SortingAlgorithms.merge_sort(
            patients.copy(),
            key=lambda x: x.patient_id
        )
        merge_time = time.perf_counter() - start

        print(
            f"{size:<8} | "
            f"{linear_time:.6f} | "
            f"{binary_time:.6f} | "
            f"{bubble_time:.6f} | "
            f"{merge_time:.6f}",
            flush=True
        )

    print("-" * 75)
    print("Performance Analysis Completed.")



# ============================================================
# TEST PART 3
# ============================================================



if __name__=="__main__":


    print("\n\nPART 3 TEST")



    patients = PerformanceAnalyzer.generate_patients(10)



    print("\nBefore Sorting:")


    for p in patients:

        print(
            p.patient_id,
            p.age
        )




    sorted_patients = SortingAlgorithms.merge_sort(

        patients,

        lambda x:x.age

    )



    print("\nAfter Sorting By Age:")


    for p in sorted_patients:


        print(
            p.patient_id,
            p.age
        )





    result = SearchingAlgorithms.linear_search(

        patients,

        5

    )



    print("\nSearch Result:")


    if result:

        result.display()



    PerformanceAnalyzer.run_analysis()


# ============================================================
# PART 4
# MAIN HOSPITAL MANAGEMENT SYSTEM
# Connects all Data Structures
# ============================================================



class HospitalManagementSystem:


    def __init__(self):

        # Linked Lists

        self.active_patients = LinkedList()

        self.cancelled_records = LinkedList()



        # Queue

        self.patient_queue = PatientQueue()



        # Emergency Queue

        self.emergency_queue = EmergencyQueue()



        # Trees

        self.patient_tree = PatientBST()

        self.history_tree = HistoricalAVL()



        # Undo Redo

        self.history = UndoRedoSystem()



        # Appointment Storage

        self.appointments = []



        # ID generator

        self.patient_id = 100

        self.appointment_id = 5000





    # ========================================================
    # Register Patient
    # ========================================================


    def register_patient(self):


        name=input("Enter Patient Name: ")

        age=int(input("Enter Age: "))

        gender=input("Enter Gender: ")

        disease=input("Enter Disease: ")



        self.patient_id += 1



        patient=Patient(

            self.patient_id,

            name,

            age,

            gender,

            disease

        )



        self.active_patients.insert(patient)


        self.patient_tree.insert(patient)



        self.history.add_operation(

            "Registered Patient "+str(patient.patient_id)

        )


        print(
            "\nPatient Registered Successfully!"
        )


        patient.display()





    # ========================================================
    # Add Patient Queue
    # ========================================================


    def add_queue(self):


        pid=int(input("Enter Patient ID: "))


        patient=self.patient_tree.search(pid)



        if patient:


            self.patient_queue.enqueue(patient)


        else:

            print("Patient Not Found")






    # ========================================================
    # Emergency Patient
    # ========================================================


    def emergency_patient(self):


        pid=int(input("Enter Patient ID: "))


        priority=int(
            input(
                "Enter Emergency Priority (1 Highest): "
            )
        )



        patient=self.patient_tree.search(pid)



        if patient:


            self.emergency_queue.insert(
                patient,
                priority
            )



        else:

            print("Patient Not Found")






    # ========================================================
    # Serve Patient
    # ========================================================


    def serve_patient(self):


        patient=self.emergency_queue.remove()



        if patient is None:


            patient=self.patient_queue.dequeue()



        if patient:


            print(
                "\nNow Consulting:",
                patient.name
            )


        else:

            print("No Waiting Patient")






    # ========================================================
    # Book Appointment
    # ========================================================


    def book_appointment(self):


        pid=int(input("Enter Patient ID: "))


        patient=self.patient_tree.search(pid)



        if patient is None:

            print("Patient Not Found")

            return




        doctor=input("Doctor ID: ")

        time=input("Appointment Time: ")

        fee=int(input("Consultation Fee: "))


        self.appointment_id += 1



        appointment=Appointment(

            self.appointment_id,

            patient,

            doctor,

            time,

            fee

        )



        self.appointments.append(
            appointment
        )


        patient.appointments.append(
            appointment
        )



        self.history.add_operation(

            "Booked Appointment "+str(
                appointment.appointment_id
            )

        )



        print("\nAppointment Booked Successfully!")

        print("Appointment ID :", appointment.appointment_id)

        appointment.display()






    # ========================================================
    # Cancel Appointment
    # ========================================================


    def cancel_appointment(self):


        aid=int(
            input(
                "Enter Appointment ID: "
            )
        )



        for appointment in self.appointments:


            if appointment.appointment_id == aid:



                appointment.status="Cancelled"



                self.cancelled_records.insert(
                    appointment
                )



                self.history_tree.insert(
                    appointment
                )



                self.history.add_operation(

                    "Cancelled Appointment "+str(aid)

                )



                print(
                    "Appointment Cancelled and Archived"
                )


                return



        print("Appointment Not Found")







    # ========================================================
    # Search Patient
    # ========================================================


    def search_patient(self):


        pid=int(
            input(
                "Enter Patient ID: "
            )
        )



        result=self.patient_tree.search(pid)



        if result:


            result.display()


        else:


            print(
                "Patient Not Found"
            )






    # ========================================================
    # Search Historical Appointment
    # ========================================================


    def search_history(self):


        aid=int(
            input(
                "Appointment ID: "
            )
        )



        result=self.history_tree.search(aid)



        if result:


            result.display()


        else:


            print(
                "No Historical Record"
            )






    # ========================================================
    # Display Patients
    # ========================================================


    def display_patients(self):


        print(
            "\nACTIVE PATIENT RECORDS"
        )


        self.active_patients.display()






    # ========================================================
    # Display Cancelled Records
    # ========================================================


    def display_cancelled(self):


        print(
            "\nCANCELLED RECORDS"
        )


        self.cancelled_records.display()






    # ========================================================
    # Sorting
    # ========================================================


    def sort_patients(self):


        data=self.active_patients.to_array()



        print(
            "\n1. Sort By Age"
        )

        print(
            "2. Sort By Patient ID"
        )



        choice=input("Choice: ")




        if choice=="1":


            result=SortingAlgorithms.merge_sort(

                data,

                lambda x:x.age

            )



        else:


            result=SortingAlgorithms.merge_sort(

                data,

                lambda x:x.patient_id

            )




        for p in result:


            print(
                p.patient_id,
                p.name,
                p.age
            )







    # ========================================================
    # Menu
    # ========================================================


    def menu(self):


        while True:


            print(
                """
================================================
 SMART HOSPITAL MANAGEMENT SYSTEM
================================================

1. Register New Patient

2. Add Patient To Queue

3. Register Emergency Patient

4. Serve Next Patient

5. Book Appointment

6. Cancel Appointment

7. Search Patient

8. Search Historical Appointment

9. Display Active Patients

10. Display Cancelled Records

11. Sort Patient Records

12. Undo Operation

13. Redo Operation

14. Performance Statistics

15. Exit

================================================
"""
            )



            choice=input(
                "Enter Choice: "
            )




            if choice=="1":

                self.register_patient()



            elif choice=="2":

                self.add_queue()



            elif choice=="3":

                self.emergency_patient()



            elif choice=="4":

                self.serve_patient()



            elif choice=="5":

                self.book_appointment()



            elif choice=="6":

                self.cancel_appointment()



            elif choice=="7":

                self.search_patient()



            elif choice=="8":

                self.search_history()



            elif choice=="9":

                self.display_patients()



            elif choice=="10":

                self.display_cancelled()



            elif choice=="11":

                self.sort_patients()



            elif choice=="12":

                self.history.undo()



            elif choice=="13":

                self.history.redo()



            elif choice=="14":

                PerformanceAnalyzer.run_analysis()



            elif choice=="15":

                print(
                    "Program Closed"
                )

                break



            else:

                print(
                    "Invalid Choice"
                )







# ============================================================
# PROGRAM START
# ============================================================


if __name__=="__main__":


    hospital = HospitalManagementSystem()


    hospital.menu()