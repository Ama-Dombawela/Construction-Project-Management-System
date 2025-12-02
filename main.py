# Importing the required libraries.
import datetime

# Setting today's date .
today = str(datetime.date.today())

flag = True

# initializing varibles and lists.
pro_code_list = ["2"]
clients_name_list = ['A.Dombawela']
s_date_list = ['12/12/2023']
e_date_list = ['01/01/2024']
no_worker_count = 1000
pro_status_list = ['ongoing']
no_workers_proj = [10]

ongoing_projects = []
completed_projects = [[], [], [], [], [], []]
onhold_projects = [[], [], [], [], [], []]
no_available_workers = 500

data = []

# adding detils for ongoing project list
ongoing_projects.append(pro_code_list)
ongoing_projects.append(clients_name_list)
ongoing_projects.append(s_date_list)
ongoing_projects.append(e_date_list)
ongoing_projects.append(no_workers_proj)
ongoing_projects.append(pro_status_list)

# displaying main menu
while flag:
    choice = 0
    print("                                   XYZ Company")
    print("                                   Main Menu")

    print("1. Add a new project to existing projects.")
    print("2. Remove a completed project from existing projects.")
    print("3. Add new workers to available workers group.")
    print("4. Update details on ongoing projects.")
    print("5. Project Statistics.")
    print("6. Exit.")

   
    choice = int(input("                                          enter your choice:"))#taking inputs.

    # using if condition
    if choice == 1:

        # Looping the Add New Project menu also
        flag1 = True
        while flag1:


            # displaying the User Interface of Add new project
            print("                                                            XYZ Company")
            print("                                                         Add a new project")
            #taking inputs.
            in_pro_code = input("Project Code        - ")

            # Checking if the inputed project code is valid
            while True:
                if not (in_pro_code.isnumeric()):
                    print("Invalid Input")#printing the input is valid.
                    in_pro_code = input("Project Code        - ")#taking inputs
                else:
                    break
            pro_code_add = in_pro_code

            if pro_code_add == "0":
                break
            # checking if the inputed clients name is valid
            #taking inputs.
            in_name = input("Clients Name        - ")
            for x in in_name:
                if not (x in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
                              'S', 'T',
                              'U', 'V', 'W', 'X', 'Y', 'Z',
                              'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
                              's', 't',
                              'u', 'v', 'w', 'x', 'y', 'z', " ", "."]):
                    print("Invalid name inputed")#print the input is invalid.
                    in_name = input("Clients Name        - ")#taking inputs
                    break
            c_name = in_name

            while True:
                #taking inputs.
                s_date = input("Start today          - ")
                # checking if the inputed start date is valid
                if (len(s_date) == 10) and (s_date[0:2] in ["01", "02", "03", "04", "05", "06", "07", "08", "09",
                                                            "10", "11", "12", "13", "14", "15", "16", "17", "18",
                                                            "19", "20", "21", "22", "23", "24", "25", "26", "27", "28",
                                                            "29", "30", "31"]) and (s_date[2] == "/") and (
                        s_date[3:5] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]) and (
                        s_date[5] == "/") and (int(s_date[3:5]) > int(today[5:7]) or (
                        int(s_date[6:]) >= int(today[:4]) or (int(s_date[0:2]) >= int(today[-2:])))):
                    break
                else:
                    print("Invalid date Inputed,enter in the format DD/MM/YYYY")#print the input is invalid

            while True:
                # checking if the inputed expected end date is valid.
                #taking inputs.
                exp_e_date = input("Expected end today   - ")
                if (len(exp_e_date) == 10) and (
                        exp_e_date[0:2] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
                                            "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
                                            "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31"]) and (
                        exp_e_date[2] == "/") and (
                        exp_e_date[3:5] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11",
                                            "12"]) and (exp_e_date[5] == "/") and (
                        int(exp_e_date[6:]) > int(s_date[6:]) or (int(exp_e_date[0:2]) >= int(s_date[0:2])) or (
                        int(exp_e_date[3:5]) >= int(s_date[3:5]))):
                    break
                else:
                    print("Invalid date Inputed,enter in the format DD/MM/YYYY")#print the input is invalid.
            #taking inputs.
            input_num_workers = input("Number of workers   - ")
            # checking if the inputed number of workers are valid
            while True:
                if not (in_pro_code.isnumeric()):
                    print("Input is invalid")#print the input is invalid.
                    input_num_workers = input("Number of workers   - ")#taking inputs
                else:
                    break
            no_workers = input_num_workers

            if not (int(no_workers) <= no_available_workers):
                print("Sorry, the project can not be done. There are only", no_available_workers,
                      "workers available and for this project", no_workers,
                      "workers were requested. ")#printing that project cannot be done as available workers are less than needed workers.
                continue

            #taking inputs
            input_status = input("Project status(onhold/ongoing/completed)      - ")
            
            # checking if the inputed project status is valid
            if not (x in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
                          'S', 'T',
                          'U', 'V', 'W', 'X', 'Y', 'Z',
                          'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
                          's', 't',
                          'u', 'v', 'w', 'x', 'y', 'z', " ", "."]):
                print("Input is invalid.enter the correct input(onhold/ongoing/completed)")#print that input is invalid.
                #taking inputs.
                input_status = input("Clients Name        - ")
                break
            pro_status = input_status

            invalid_inp = True
            while invalid_inp:
                #taking inputs.
                save = input("Do you want to save the project (Yes/No)? ").lower()
                if save == "yes":
                    pro_code_list.append(pro_code_add)
                    clients_name_list.append(c_name)
                    s_date_list.append(s_date)
                    e_date_list.append(exp_e_date)
                    no_workers_proj.append(int(no_workers))
                    no_available_workers -= int(no_workers)
                    pro_status_list.append(pro_status)
                    flag1 = False
                    invalid_inp = False
                    print("project saved")#print that project is saved.
                    
                elif save == 'no':
                    flag1 = False
                    invalid_inp = False
                    print('project not saved')#print that project is not saved
                else:
                    print("Input is invalid.enter the correct input(Yes/No)")#print that input is invalid.
                    invalid_inp = True
                    
                    
                ## adding detils for ongoing project list
                ongoing_projects.clear()
                ongoing_projects.append(pro_code_list)
                ongoing_projects.append(clients_name_list)
                ongoing_projects.append(s_date_list)
                ongoing_projects.append(e_date_list)
                ongoing_projects.append(no_workers_proj)
                ongoing_projects.append(pro_status_list)



    #Displaying the user interface to Remove completed project
    elif choice == 2:
        print("                                      XYZ Company")
        print("                                 Remove Completed Project")
        #takin inputs.
        pro_code_rm = input("Project Code: ")#taking inputs.
        
        #looping using while.
        inc_inp = True
        while inc_inp:
            #taking inputs.
            remove = input("Do you want to remove the project (Yes/No): ").lower()
            #Using if condition
            if remove == "yes":
                #removing the project and adding it to completed_projects list.
                index_r = pro_code_list.index(pro_code_rm)
                completed_projects[0].insert(len(completed_projects[0]), pro_code_list.pop(index_r))
                completed_projects[1].insert(len(completed_projects[1]), clients_name_list.pop(index_r))
                completed_projects[2].insert(len(completed_projects[2]), s_date_list.pop(index_r))
                completed_projects[3].insert(len(completed_projects[3]), e_date_list.pop(index_r))
                no_available_workers += int(ongoing_projects[4][index_r])
                completed_projects[4].insert(len(completed_projects[4]), no_workers_proj.pop(index_r))
                completed_projects[5].insert(len(completed_projects[5]), pro_status_list.pop(index_r))
                print(ongoing_projects)
                inc_inp = False
            elif remove == "no":
                inc_inp = False
                print('project is removed')#print that project is removed.
            else:
                print('Input is invalid.enter a correct input(Yes/No).')#print the input is invalid.
                inc_inp = True


    #Displaying the user interface to add new workers
    elif choice == 3:
        print("                                                          XYZ Company")
        print("                                                        Add new workers")
        no_workers_add = int(input('Number of workers to add: '))
        inv_add = True

        #looping the add new workers menu.
        while inv_add:
            #taking inputs.
            add = input("Do you want to add (Yes/No):").lower()
            #using if condition.
            if add == "yes":
                no_worker_count = no_worker_count + no_workers_add
                print('Workers were added')#print that workers were added.
                

                inv_add = False
            elif add == "no":
                inv_add = False
                print('Workers not added')#printing that workers are not added.
            #checking if the input is correct.
            else:
                print('Input is invalid.Enter a correct input(yes/No).')#printing that input is invalid.
                inv_add = True



    #Displaying user interface to update project details.
    elif choice == 4:
        #looping the update projects details menu.
        flag2 = True
        while flag2:
            print("                                                             XYZ Company")
            print("                                                        Update Project Details")
            #taking inputs.
            in_pro_code = input("Project Code        - ")

            #checking if the inputed proj_code is valid.
            while True:
                if in_pro_code.isnumeric():
                    break
                else:
                    print("Invalid Input")#printig that input is invalid.
                    #taking inputs.
                    in_pro_code = input("Project code   - ")
                    break
            pro_code_up = in_pro_code

            if int(pro_code_up) == 0:
                break#breking the loop.

            #checking if the inputed clients name is valid.
            #taking inputs.
            in_name = input("Clients Name        - ")
            for x in in_name:
                if not (x in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
                              'S', 'T',
                              'U', 'V', 'W', 'X', 'Y', 'Z',
                              'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
                              's', 't',
                              'u', 'v', 'w', 'x', 'y', 'z', " ", "."]):
                    print("Invalid name ")#printing that name is invalid.
                    #taking inputs
                    c_name = input("Clients Name        - ")
                    break
            clients_name_u = in_name
            
            while True:
                #taking inputs.
                s_date_u = input("Start today          - ")
                #checking if the inputed start date is valid.
                if (len(s_date_u) == 10) and (
                        s_date_u[0:2] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12",
                                        "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24",
                                        "25", "26", "27", "28", "29", "30", "31"]) and (s_date_u[2] == "/") and (
                        s_date_u[3:5] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]) and (
                        s_date_u[5] == "/") and (int(s_date_u[3:5]) > int(today[5:7]) or (
                        int(s_date_u[6:]) >= int(today[:4]) or (int(s_date_u[0:2]) >= int(today[-2:])))):
                    break
                else:
                    print("Invalid date Inputed,enter in the format DD/MM/YYYY")#printing that input is invalid.
           
            while True:
                #taking inputs.
                exp_e_date_u = input("Expected end today   - ")
                 #checking if the inputed end date is valid
                if (len(exp_e_date_u) == 10) and (
                        exp_e_date_u[0:2] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11",
                                            "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22",
                                            "23", "24", "25", "26", "27", "28", "29", "30", "31"]) and (
                        exp_e_date_u[2] == "/") and (
                        exp_e_date_u[3:5] in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11",
                                            "12"]) and (exp_e_date_u[5] == "/") and (
                        int(exp_e_date_u[6:]) > int(s_date_u[6:]) or (int(exp_e_date_u[0:2]) >= int(s_date_u[0:2])) or (
                        int(exp_e_date_u[3:5]) >= int(s_date_u[3:5]))):
                    break
                else:
                    print("Invalid date Inputed,enter in the format DD/MM/YYYY")#printing that date is invalid.
                    
            #taking inputs
            input_num_workers = input("Number of workers   - ")
            #checking if the inputed number of workers are valid. 
            for x in input_num_workers:
                if not (x in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]):
                    print("Input is invalid.")#printing that input is valid.
                    #taking inputs.
                    input_num_workers = input("Number of workers   - ")
                    break
            no_workers_u = input_num_workers
            if not (int(no_workers_u) <= no_available_workers):
                print("Sorry, the project can not be done. There are only", no_available_workers,
                      "workers available and for this project", no_workers_u,
                      "workers were requested. ")#printing that project cannot be done as available workers are less than needed workers.
                continue
            #checking if inputed project status is valid.
            pro_status_up = input("Project status(onhold/ongoing/completed)      - ")
            for x in pro_status_up:
                if not (x in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
                              'S', 'T',
                              'U', 'V', 'W', 'X', 'Y', 'Z',
                              'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
                              's', 't',
                              'u', 'v', 'w', 'x', 'y', 'z', " ", "."]):
                    print("Input is invalid.enter the correct input(onhold/ongoing/completed)")
                    #taking inputs
                    input_status = input("project status        - ")
                    
            while True:
                #asking wheather to update the project.
                update = input("Do you want to update the project details(Yes/No)? ").lower()
                if update=="yes" or update=="no":
                    break
                else:
                    print('invalid input')
                    
                
                
                #using if condition to check if the input is valid.
                if update == "yes":
                  # if the status is onhold and that project was in ongoing_projects adding that project to onhold projects list.
                        if (pro_code_up in ongoing_projects[0]) and (pro_status_up == "onhold"):
                            index_r = pro_code_list.index(str(pro_code_up))
                            onhold_projects[0].insert(len(onhold_projects[0]), pro_code_up)
                            onhold_projects[1].insert(len(onhold_projects[1]), clients_name_u)
                            onhold_projects[2].insert(len(onhold_projects[2]), s_date_u)
                            onhold_projects[3].insert(len(onhold_projects[3]), exp_e_date_u)
                            no_available_workers += int(ongoing_projects[4][index_r])
                            onhold_projects[4].insert(len(onhold_projects[4]), no_workers_u)
                            pro_status_list.pop(index_r)
                            onhold_projects[5].insert(len(onhold_projects[5]), "onhold")
                            in_inp = False

                        #if project status is ongoing and that project was in onhold_projects,adding that project to ongoing projects list.
                        elif (pro_code_up in onhold_projects[0]) and (pro_status_up == "ongoing"):
                            index_r = pro_code_list.index(str(pro_code_up))
                            ongoing_projects[0].insert(len(ongoing_projects[0]), pro_code_up)
                            ongoing_projects[1].insert(len(ongoing_projects[1]), clients_name_u)
                            ongoing_projects[2].insert(len(ongoing_projects[2]), s_date_u)
                            ongoing_projects[3].insert(len(ongoing_projects[3]), exp_e_date_u)
                            no_available_workers += int(onhold_projects[4][index_r])
                            ongoing_projects[4].insert(len(ongoing_projects[4]), no_workers_u)
                            pro_status_list.pop(index_r)
                            ongoing_projects[5].insert(len(ongoing_projects[5]), "ongoing")
                            in_inp = False
                            
                        else:
                            index_u = pro_code_list.index(pro_code_up)
                            clients_name_list[index_u] = clients_name_u
                            s_date_list[index_u] = s_date_u
                            e_date_list[index_u] = exp_e_date_u
                            no_workers_proj[index_u] = int(no_workers_u)
                            pro_status_list[index_u] = pro_status_up
                            flag2 = False
                            in_inp = False
                            print("details are updated")
                            break#breaking the loop.
                elif update == 'no':
                        flag2 = False
                        invalid_inp = False
                else:
                        print("Invalid Input")#printing that input is invalid.
                        invalid_inp = True
                        # adding details for ongoing project list
                        ongoing_projects.clear()
                        ongoing_projects.append(pro_code_list)
                        ongoing_projects.append(clients_name_list)
                        ongoing_projects.append(s_date_list)
                        ongoing_projects.append(e_date_list)
                        ongoing_projects.append(no_workers_proj)
                        ongoing_projects.append(pro_status_list)

                        # adding details for onhold project list
                        onhold_projects.clear()
                        onhold_projects.append(pro_code_list)
                        onhold_projects.append(clients_name_list)
                        onhold_projects.append(s_date_list)
                        onhold_projects.append(e_date_list)
                        onhold_projects.append(no_workers_proj)
                        onhold_projects.append(pro_status_list)
                      
                        
                    
    # displaying the user interface for project statistics
    elif choice == 5:
        print("                                              XYZ Company")
        print("                                           Project Statistics")
        print('number of ongoing projects   -', len(ongoing_projects[0]))
        print("number of completed projects -", len(completed_projects[0]))
        print("number of on hold projects -", len(onhold_projects[0]))
        print("number of availble workers to assign -", no_available_workers)

        #looping the project statistics menu.
        flag3 = True
        while flag3:
            #taking inputs.
            stat_add = input('Do you want to add the project (Yes/No):').lower()
            #if condition
            #checking if the correct input is entered.
            if stat_add == "yes":
                flag3 = False
                print("Project added.")#printing that project is added
            elif stat_add == 'no':
                flag3 = False
                print('Project not added.')#printing that project is not added
            else:
                print('Input is invalid.enter a correct input(Yes/No).')#printinh that input is inavlid.
                flag3 = True
                
    #exitting the program.
    elif choice == 6:
        flag = False
        print('succesfully exited the program')#printing that succsfully exited the program.
        
#adding detils for data list
data.append(pro_code_list)
data.append(clients_name_list)
data.append(s_date_list)
data.append(e_date_list)
data.append(no_worker_count)
data.append(pro_status_list)
