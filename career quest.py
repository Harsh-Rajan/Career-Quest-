import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
print('Hey there, Welcome to Career Quest')
print('''\nHere you can find about all the fields and
      careers that lie ahead of you''')
print('\nBut we would like to know about you first')
print('Please enter the following information correctly:-')
name=input('\nEnter your full name ')
age=int(input(' Pls enter your age '))
stream=input('''Pls select the stream you have chosen :- 
        1. PCM
        2. PCB
        3. Commerce
        4.Arts
        ''')
print('''Now rate yourself on a scale of 1-10 for the following skills :-''')
logic=int(input('Logical Thinking  :  '))
research=int(input('Research and Observation  :  '))
commute=int(input('Communication  :  '))
creative=int(input('Creativity  :  '))
business=int(input('Business Aptitude  :  '))
choice=input('''Would u want to discover potential career
options acoording to Your 
        1. Stream 
        OR
        2. Best Skill
        ''')
if choice == '1':
    print('Okay')
    if stream == '3':
        print('Showing u options related to Commerce\n')
        print('''\t1. Actuary: An actuary uses mathematics, 
              statistics and probability to analyse financial
              risks and help insurance companies 
              make decisions.''')
        print('''\n\t2. Chartered Accountant : A CA manages financial
              records, taxation, auditing and
              financial planning for individuals and 
              businesses.''')
        print('''\n\t3.  Financial Analyst: A financial analyst
              studies financial data, company performance
              and market trends to help businesses and 
              investors make financial decisions.''')
        print('''\n\t4. Company Secretary (CS): A Company Secretary
              ensures that businesses follow corporate laws,
              government regulations and legal procedures.''')
        print('''\n\t5. Forensic Accountant: A forensic accountant
              investigates financial fraud, money laundering
              and suspicious transactions by examining
              financial records.''')
        print('''\n\t6. Investment Banker: Investment bankers
                    help companies raise capital, manage mergers
                    and acquisitions, and handle major
                    financial transactions.''')
        print('''\n\t7. Private Equity Professional: Private equity 
              professionals invest in companies, help improve their 
              performance and aim to generate profits from those
              investments.''')
        a=int(input('\nTo know further about a field select the particular option '))
        if a==1:
            print('''\nRequired Qualification: Graduation in Actuarial Science,
                  Mathematics, Statistics or Economics,
                  alongside professional examinations from
                  the Institute of Actuaries of India (IAI).
                  
Skills required:   Advanced mathematics, statistics,
                   logical reasoning, analytical thinking and
                   problem-solving.
                  
Job opportunities: Insurance companies,
                   pension funds,
                   consulting firms, 
                   banks and risk management departments.''')
            b=np.arange(2021,2026)
            values1=[2866,3975,5130,7624,11555]
            values2=[803,1083,1391,3905,4543]
            plt.bar(b,values1,color='g',width=0.40)
            plt.bar(b+0.40,values2,color='cyan',width=0.40)
            plt.xlabel('Year')
            plt.ylabel('students from IAI')
            plt.legend(['Students who appeared','Students who qualified'],
                       loc='upper right')
            plt.title('Qualification Rate')
            plt.show()
            c=input('\nWould u like to see how many students actually landed a job ')
            if c=='yes':
                d=np.arange(2021,2026)
                values3=[1750,1800,1900,2100,2400]
                values4=[500,525,430,625,700]
                plt.bar(d,values3,color='purple',width=0.30)
                plt.bar(d+0.30,values4,color='yellow',width=0.30)
                plt.xlabel('Year')
                plt.ylabel('Students in IAI')
                plt.title('Students who landed a job')
                plt.legend(['Students who enrolled','Students who got a job'],
                           loc='upper right')
                plt.show()
                print('''\nAlthough it is a very underrated option 
                      but it still produces a higher yield than
                      most mainstream options''')
            else:
                print('You should')
        elif a==2:
            print('''\nRequired qualification: Professional CA
                   qualification from ICAI.
                   Students can start through the CA Foundation
                   route after Class 12th.

Skills required:   Accounting, mathematics,
                   analytical thinking,
                   attention to detail,
                   time management and problem-solving.

Job opportunities: Audit firms, banks, multinational companies,
                   government organisations, financial consultancies
                   and independent practice.

Career outlook:    There is demand for qualified CAs across industries.
                   However, completing the professional examinations is
                   the biggest challenge. 
                   Good salaries become more accessible with 
                   qualification, experience and specialisation.''')
            d=np.arange(2021,2026)
            values5=[210437,219744,240670,162337,292376]
            values6=[59590,60557,66992,27607,50944]
            plt.bar(d,values5,color='orange',width=0.25)
            plt.bar(d+0.25,values6,color='magenta',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('No of students')
            plt.title('Students who cleared C.A.')
            plt.legend(['Students who appeared','Students who passed'],
                       loc='upper right')
            plt.show()
            e=input('''\nWould u like to how many people
who cleared the exam are now employed ''')
            if e=='yes':
                f=np.arange(2021,2026)
                values7=[59590,60557,66992,27607,50944]
                values8=[6000,6050,2750,5700,5900]
                plt.bar(f,values7,color='orange',width=0.25)
                plt.bar(f+0.25,values8,color='green',width=0.25)
                plt.xlabel('Year')
                plt.ylabel('Graduate Students')
                plt.title('Students wo end up employed')
                plt.legend(['Students who Passed','Employed Students'],
                           loc='upper right')
                plt.show()
                f=input('''\nWould u like to know the growth
of the average salary of a C.A. ''')
                if f=='yes':
                    values9=np.arange(2021,2026)
                    values10=[9.2,12.48,11.17,12.49,13.33]
                    plt.plot(values9,values10)
                    plt.title('Salary Growth')
                    plt.xlabel('Year')
                    plt.ylabel('Salary in lakhs')
                    plt.xticks(values9)
                    plt.show()
                else:
                    print('\nYou Should')
            else:
                print('\nYou Should')
        elif a==3:
            print('''\nRequired qualification: Bachelor's degree in Finance,
                   Commerce, Economics or Accounting. CFA or other
                   finance certifications can improve
                   career prospects.

Skills required:   Financial knowledge, analytical thinking,
                   Excel, communication, research and problem-solving.

Job opportunities: Banks, investment firms, insurance companies,
                   financial consultancies, multinational 
                   corporations and stock market
                   research firms.''')
            g=np.arange(2021,2026)
            values10=[18000,21000,24000,28000,32000]
            values11=[4000,4500,2900,5500,6000]
            plt.bar(g,values10,color='red',width=0.25)
            plt.bar(g+0.25,values11,color='green',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('No of students')
            plt.title('Students who Became F.A.')
            plt.legend(['Students who pursued this career','Students who got jobs'],
                       loc='upper right')
            plt.show()
            h=input('''\nWould u like to know about the trend of
job opportunities in this field ''')
            if h=='yes':
                values12=np.arange(2021,2026)
                values13=[6250,8000,9275,9000,8234]
                plt.plot(values12,values13)
                plt.title('Job Opportunities')
                plt.xlabel('Year')
                plt.ylabel('Job opprotunities Created')
                plt.xticks(values12)
                plt.show()
            else:
                print('\nYou Should')
            print('''\nFinancial Analyst earn quite well and
their studies are  also not very difficult......
but due to high competitom
securing jobs is the hardest part''')
        elif a==4:
            print('''\nRequired qualification: Professional Company
                   Secretary qualification from the Institute of Company
                   Secretaries of India (ICSI). Students can begin
                   through the CSEET/Foundation-entry route applicable
                   under current ICSI rules after Class 12th.
 
Skills required:   Legal knowledge, communication,
                   business understanding, attention to detail,
                   organisation and analytical thinking.
           
Job opportunities: Corporate companies, law firms,
                   consultancy firms, financial institutions,
                   government organisations and independent
                   professional practice.''')
            i=np.arange(2021,2026)
            values14=[210000,197000,191000,183000,187000]
            values15=[3120,2485,4198,3567,3709]
            plt.bar(i,values14,color='cyan',width=0.25)
            plt.bar(i+0.25,values15,color='pink',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('No of students who pursued C.S')
            plt.title('Students who Became C.S.')
            plt.legend(['Students who pursued this career','Students who became C.S'],
                       loc='upper right')
            plt.show()
            j=input('''\nWould u like to see the avg salary
growth yearly ''')
            if j=='yes':
              values16=np.arange(2021,2026)
              values17=[7.5,8.6,6.7,7.1,7.8]
              plt.plot(values16,values17)
              plt.title('Salary growth')
              plt.xlabel('Year')
              plt.ylabel('INCOME in lakhs')
              plt.xticks(values16)
              plt.show()    
            else:
                print('\nYou should')
        elif a==5:
            print('''\nRequired qualification: Bachelor's degree
                   in Commerce, Accounting or Finance.
                   CA qualification followed by specialised
                   forensic accounting training
                   is a strong pathway.

Skills required:   Accounting, investigation,
                   analytical thinking, attention to detail,
                   data analysis and report writing.
            
Job opportunities: Audit firms,
                   forensic investigation companies, banks,
                   financial consultancies, insurance companies
                   and corporate fraud investigation departments.''')
            k=np.arange(2021,2025)
            values18=[39,67,100,47]
            values19=[28,46,91,45]
            plt.bar(k,values18,color='blue',width=0.25)
            plt.bar(k+0.25,values19,color='red',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('No of students who pursued Forensic accountant')
            plt.title('Students who Became F.A.')
            plt.legend(['Students who pursued this career','Students who became F.A.'],
                        loc='upper right')
            plt.show()
            l=input('''\nWould like to know about the
income growth of Forensic Accontant ''')
            if l=='yes':
                values20=np.arange(2021,2026)
                values21=[4,6,7,5.2,5.3]
                plt.plot(values20,values21)
                plt.title('Salary growth')
                plt.xlabel('Year')
                plt.ylabel('INCOME in lakhs')
                plt.xticks(values20)
                plt.show()
            else:
                print('you should')
            print('''\nIt is a very niche career choice 
and a very difficult one also.....not many many
people know about this ''')
        elif a==6:
            print('''\nRequired qualification: Bachelor's degree in Finance,
                   Economics, Accounting or Commerce.
                   An MBA in Finance or CFA qualification
                   can be advantageous.

Skills required:   Financial analysis, mathematics,
                   communication, negotiation, 
                   financial modelling,
                   decision-making and research.
           
Job opportunities: Investment banks,
                   financial institutions, securities firms,
                   corporate finance departments and mergers
                   and acquisitions advisory firms.''')
            m=np.arange(2021,2026)
            values22=[14000,16000,17000,14000,18000]
            values23=[150,170,110,160,120]
            plt.bar(m,values22,color='blue',width=0.25)
            plt.bar(m+0.25,values23,color='yellow',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('No of students who pursued Investment Bankeing')
            plt.title('Students who Became I.B.')
            plt.legend(['Students who pursued this career','Students who became I.B.'],
                         loc='upper right')
            plt.show()
            print('''\nThis is a highly competetive field and 
no amount of data about salaries and
job opportunities are available........its is
a high paying but tiring job''')
        elif a==7:
            print('''\nRequired qualification: Bachelor's degree
                    in Finance, Commerce, Accounting
                    or Economics. MBA in Finance,
                    CA or CFA can be beneficial.
             
Skills required:    Financial modelling,
                    investment analysis, negotiation,
                    business strategy, research and decision-making.
 
Job opportunities: Private equity firms, 
                    investment funds, venture capital firms and 
                    financial investment companies.
            
Important:         This is generally not an
                    entry-level career immediately after graduation.
                    Many professionals first gain experience in
                    investment banking, consulting or financial analysis''')
            n=input('''\n\nwould You like to see how
many people migrate from different sectors 
to this field ''')
            if n=='yes':
                o=np.arange(2021,2026)
                values24=[7,5,8,11,9]
                values25=[30,26,40,52,31]
                values26=[12,19,21,11,8]
                plt.bar(o,values24,color='cyan',width=0.25)
                plt.bar(o+0.25,values25,color='green',width=0.25)
                plt.bar(o+0.50,values26,color='pink',width=0.25)
                plt.xlabel('year')
                plt.ylabel('People')
                plt.title('People migratung from Dfferent Sectors')
                plt.legend(['Migrating C.A.s','Migrating Investment BAnkers',
                            'Migrating Managment counsltants'])
                plt.show()
            else:
                print('\nYou should')
            p=input('''\nWould u like to see the salary
growth of a private equity professional ''') 
            if p=='yes':
                values27=np.arange(2021,2026)
                values28=[25,29,22,40,35]
                plt.plot(values27,values28)
                plt.title('income growth')
                plt.xlabel('Year')
                plt.ylabel('LPA')
                plt.xticks(values27)
                plt.show()
            else:
                print('\nYou should')
            print('''\nOnly experienced worker of other
 sector migrate here after gaining alot of experience
 in their repective field , competitive atmosphere 
 is absent but only few people are able to 
 actually pursue this''')
        else:
            print('Kya dikkat hai man')
    else:
        print('')
elif choice == '2':
    print('okay')
else:
    print('Are U Dumb')
