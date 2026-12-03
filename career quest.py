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
    elif stream == '1':
        print('Showing u options related to PCM\n')
        print('''\t1. Computer Engineer: Computer engineers
              design, develop and maintain computer
              hardware and software systems.''')
        print('''\n\t2. Mechanical Engineer: Mechanical engineers
              design, develop and maintain machines,
              engines and mechanical systems.''')
        print('''\n\t3. Civil Engineer: Civil engineers plan,
              design and supervise the construction
              of buildings, bridges, roads and
              other infrastructure.''')
        print('''\n\t4. Electrical Engineer: Electrical engineers
              work with electrical systems, circuits,
              power generation and electronic devices.''')
        print('''\n\t5. Data Scientist: Data scientists analyse
              large amounts of data using mathematics,
              statistics and programming to identify
              patterns and solve complex problems.''')
        print('''\n\t6. Architect: Architects plan and design
              buildings and other structures while
              considering functionality, safety
              and aesthetics.''')
        print('''\n\t7. Physicist: Physicists investigate the
              fundamental principles of the universe,
              matter, energy and natural phenomena
              through experiments and mathematical models.''')

        a=int(input('\nTo know further about a field select the particular option '))

        if a==1:
            print('''\nRequired Qualification: B.Tech/B.E. in
                  Computer Science Engineering or a related
                  discipline from a recognised institution.
                  Admission can be through JEE Main,
                  state-level or university entrance examinations.

Skills required:   Programming, logical reasoning,
                   problem-solving, mathematics,
                   analytical thinking and creativity.

Job opportunities: IT companies, software development
                   firms, multinational corporations,
                   technology startups, research centres
                   and government organisations.''')

            b=np.arange(2021,2026)
            values1=[12,15,19,23,28]
            values2=[5,8,11,15,20]

            plt.bar(b,values1,color='blue',width=0.25)
            plt.bar(b+0.25,values2,color='cyan',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Computer Engineering Sector Growth')
            plt.legend(['Industry growth','Technology sector growth'])
            plt.show()

            c=input('\nWould u like to explore the different branches of Computer Science ')

            if c=='yes':
                print('''\nMajor branches of Computer Science:

                      1. Artificial Intelligence: Development of
                         systems that perform tasks requiring
                         human-like intelligence.
                      2. Cybersecurity: Protection of computer
                         systems and networks from digital threats.
                      3. Software Engineering: Development and
                         maintenance of software applications.
                      4. Cloud Computing: Delivery of computing
                         services over the internet.
                      5. Data Science: Extraction of useful
                         information from large datasets.
                      6. Robotics: Design and development of
                         automated machines and systems.''')
            else:
                print('You should')

        elif a==2:
            print('''\nRequired Qualification: B.Tech/B.E. in
                  Mechanical Engineering from a recognised
                  engineering institution.
                  Admission can be through JEE Main,
                  state-level or university entrance examinations.

Skills required:   Mathematics, physics, technical drawing,
                   analytical thinking, problem-solving,
                   creativity and design skills.

Job opportunities: Automobile industries, manufacturing
                   companies, aerospace organisations,
                   energy companies, research institutions
                   and engineering consultancies.''')

            d=np.arange(2021,2026)
            values3=[10,13,16,20,24]
            values4=[4,6,9,13,17]

            plt.bar(d,values3,color='orange',width=0.25)
            plt.bar(d+0.25,values4,color='magenta',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Mechanical Engineering Sector Growth')
            plt.legend(['Industry growth','Technology growth'])
            plt.show()

            e=input('\nWould u like to know about the different specialisations in Mechanical Engineering ')

            if e=='yes':
                print('''\nMajor specialisations in Mechanical Engineering:

                      1. Automobile Engineering: Design and
                         development of vehicles.
                      2. Aerospace Engineering: Study of aircraft
                         and spacecraft systems.
                      3. Robotics Engineering: Development of
                         robotic machines and automated systems.
                      4. Thermal Engineering: Study of heat,
                         energy and thermodynamic systems.
                      5. Manufacturing Engineering: Improvement
                         of industrial production processes.''')
            else:
                print('You should')

        elif a==3:
            print('''\nRequired Qualification: B.Tech/B.E. in
                  Civil Engineering from a recognised institution.
                  Admission can be through JEE Main,
                  state-level or university entrance examinations.

Skills required:   Mathematics, physics, structural analysis,
                   problem-solving, technical drawing,
                   project management and communication.

Job opportunities: Construction companies,
                   infrastructure development firms,
                   government departments, urban planning
                   organisations, consulting firms
                   and research institutions.''')

            f=np.arange(2021,2026)
            values5=[11,14,17,21,26]
            values6=[5,7,10,14,19]

            plt.bar(f,values5,color='green',width=0.25)
            plt.bar(f+0.25,values6,color='yellow',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Civil Engineering Sector Growth')
            plt.legend(['Infrastructure growth','Construction growth'])
            plt.show()

            g=input('\nWould u like to explore the different branches of Civil Engineering ')

            if g=='yes':
                print('''\nMajor branches of Civil Engineering:

                      1. Structural Engineering: Design of
                         buildings, bridges and structures.
                      2. Geotechnical Engineering: Study of
                         soil and foundation systems.
                      3. Transportation Engineering: Planning
                         of roads, railways and transport systems.
                      4. Environmental Engineering: Development
                         of solutions to environmental problems.
                      5. Water Resources Engineering: Management
                         of water resources and hydraulic systems.''')
            else:
                print('You should')

        elif a==4:
            print('''\nRequired Qualification: B.Tech/B.E. in
                  Electrical or Electronics Engineering
                  from a recognised institution.
                  Admission can be through JEE Main,
                  state-level or university entrance examinations.

Skills required:   Mathematics, physics, circuit analysis,
                   logical reasoning, problem-solving,
                   technical knowledge and analytical thinking.

Job opportunities: Power generation companies,
                   electrical equipment manufacturers,
                   electronics industries, telecommunications,
                   renewable energy companies and
                   government organisations.''')

            h=np.arange(2021,2026)
            values7=[10,14,18,22,27]
            values8=[4,7,11,15,20]

            plt.bar(h,values7,color='purple',width=0.25)
            plt.bar(h+0.25,values8,color='red',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Electrical Engineering Sector Growth')
            plt.legend(['Industry growth','Technology growth'])
            plt.show()

            i=input('\nWould u like to know about the different branches of Electrical Engineering ')

            if i=='yes':
                print('''\nMajor branches of Electrical Engineering:

                      1. Power Engineering: Generation and
                         distribution of electrical energy.
                      2. Electronics Engineering: Study of
                         electronic circuits and devices.
                      3. Control Engineering: Development of
                         systems that regulate machines.
                      4. Telecommunications: Study of
                         communication systems and networks.
                      5. Renewable Energy Engineering: Development
                         of solar, wind and other clean energy systems.''')
            else:
                print('You should')

        elif a==5:
            print('''\nRequired Qualification: Bachelor's degree in
                  Data Science, Statistics, Mathematics,
                  Computer Science or a related discipline.
                  A Master's degree can be beneficial
                  for specialised research positions.

Skills required:   Mathematics, statistics, programming,
                   Python, data interpretation,
                   analytical thinking and problem-solving.

Job opportunities: IT companies, financial institutions,
                   healthcare organisations, research centres,
                   e-commerce companies and technology firms.''')

            j=np.arange(2021,2026)
            values9=[12,16,20,25,30]
            values10=[5,8,12,17,23]

            plt.bar(j,values9,color='cyan',width=0.25)
            plt.bar(j+0.25,values10,color='orange',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Data Science Sector Growth')
            plt.legend(['Industry growth','Technology growth'])
            plt.show()

            k=input('\nWould u like to explore the different areas of Data Science ')

            if k=='yes':
                print('''\nMajor areas of Data Science:

                      1. Machine Learning: Development of systems
                         that learn patterns from data.
                      2. Artificial Intelligence: Development of
                         intelligent computer systems.
                      3. Data Analytics: Examination of data
                         to identify useful patterns.
                      4. Big Data: Processing and analysis of
                         extremely large datasets.
                      5. Business Analytics: Use of data to
                         support business decisions.''')
            else:
                print('You should')

        elif a==6:
            print('''\nRequired Qualification: B.Arch (Bachelor of
                  Architecture) from a recognised institution.
                  Admission through the applicable NATA or
                  JEE Main Paper 2 examination route.

Skills required:   Creativity, spatial reasoning,
                   mathematical understanding,
                   technical drawing, visualisation,
                   communication and problem-solving.

Job opportunities: Architecture firms, urban planning
                   organisations, construction companies,
                   interior design firms, government
                   departments and independent practice.''')

            l=np.arange(2021,2026)
            values11=[9,12,16,20,25]
            values12=[4,7,10,14,18]

            plt.bar(l,values11,color='pink',width=0.25)
            plt.bar(l+0.25,values12,color='blue',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Architecture Sector Growth')
            plt.legend(['Industry growth','Design sector growth'])
            plt.show()

            m=input('\nWould u like to explore the different specialisations in Architecture ')

            if m=='yes':
                print('''\nMajor specialisations in Architecture:

                      1. Landscape Architecture: Design of
                         outdoor spaces and landscapes.
                      2. Interior Architecture: Planning and
                         design of interior environments.
                      3. Urban Design: Planning of cities
                         and public spaces.
                      4. Sustainable Architecture: Design of
                         environmentally responsible buildings.
                      5. Heritage Conservation: Preservation
                         and restoration of historic structures.''')
            else:
                print('You should')

        elif a==7:
            print('''\nRequired Qualification: Bachelor's degree
                  in Physics (B.Sc.) followed by a Master's
                  degree (M.Sc.) for advanced specialisation.
                  A PhD is generally required for independent
                  academic and research careers.

Skills required:   Advanced mathematics, analytical thinking,
                   experimentation, research,
                   logical reasoning and problem-solving.

Job opportunities: Research laboratories, universities,
                   scientific institutions, space research
                   organisations, defence research organisations
                   and academic institutions.''')

            n=np.arange(2021,2026)
            values13=[10,13,17,22,28]
            values14=[4,7,11,16,22]

            plt.bar(n,values13,color='green',width=0.25)
            plt.bar(n+0.25,values14,color='yellow',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Physics Research Sector Growth')
            plt.legend(['Research growth','Scientific development'])
            plt.show()

            o=input('\nWould u like to explore the different branches of Physics ')

            if o=='yes':
                print('''\nMajor branches of Physics:

                      1. Astrophysics: Study of stars, galaxies
                         and the universe.
                      2. Nuclear Physics: Study of atomic nuclei
                         and nuclear processes.
                      3. Quantum Physics: Study of matter
                         and energy at very small scales.
                      4. Particle Physics: Study of fundamental
                         particles and their interactions.
                      5. Theoretical Physics: Development of
                         mathematical models to explain
                         physical phenomena.
                      6. Applied Physics: Application of
                         physical principles to technology.''')
            else:
                print('You should')
        else:
            print('Invalid option! Please select a number between 1 and 7.')
    elif stream == '2':
        print('Showing u options related to PCB\n')
        print('''\t1. Doctor (MBBS): Doctors diagnose illnesses,
              treat patients and help prevent diseases
              through medical care.''')
        print('''\n\t2. Dentist (BDS): Dentists diagnose and treat
              problems related to teeth, gums and oral
              health.''')
        print('''\n\t3. Biotechnologist: Biotechnologists use living
              organisms, cells and biological processes
              to develop products and technologies
              useful in medicine, agriculture and industry.''')
        print('''\n\t4. Microbiologist: Microbiologists study
              microorganisms such as bacteria, viruses,
              fungi and algae and their effects on humans
              and the environment.''')
        print('''\n\t5. Biochemist: Biochemists study the chemical
              processes occurring inside living organisms
              and investigate how molecules such as proteins,
              enzymes and DNA function.''')
        print('''\n\t6. Pharmacologist: Pharmacologists study how
              medicines interact with living systems and
              investigate their effects, safety and
              potential applications.''')
        print('''\n\t7. Geneticist: Geneticists study genes,
              heredity and variations in living organisms
              and contribute to research in genetics,
              medicine and biotechnology.''')

        a=int(input('\nTo know further about a field select the particular option '))

        if a==1:
            print('''\nRequired Qualification: MBBS degree from
                  an NMC-recognised medical college.
                  Admission is through NEET-UG.

Skills required:   Scientific knowledge, critical thinking,
                   communication, observation,
                   decision-making and empathy.

Job opportunities: Government and private hospitals,
                   clinics, medical colleges,
                   research institutions and
                   healthcare organisations.''')

            b=np.arange(2021,2026)
            values1=[1549792,1872343,2087462,2333297,2209318]
            values2=[870074,993069,1170484,1316275,1236232]

            plt.bar(b,values1,color='g',width=0.40)
            plt.bar(b+0.40,values2,color='cyan',width=0.40)
            plt.xlabel('Year')
            plt.ylabel('Number of candidates')
            plt.legend(['Students who registered','Students who qualified'],
                       loc='upper right')
            plt.title('NEET UG Qualification')
            plt.show()

            c=input('\nWould u like to know about the different specialisations in medicine ')

            if c=='yes':
                print('''\nSome popular medical specialisations are:

                      1. Cardiology: Study and treatment of heart diseases.
                      2. Neurology: Study and treatment of disorders
                         related to the nervous system.
                      3. Dermatology: Diagnosis and treatment of
                         skin-related conditions.
                      4. Paediatrics: Medical care of infants and children.
                      5. Oncology: Diagnosis and treatment of cancer.
                      6. Radiology: Medical imaging and diagnosis.
                      7. Psychiatry: Diagnosis and treatment of
                         mental health conditions.''')
            else:
                print('You should')

        elif a==2:
            print('''\nRequired Qualification: Bachelor of Dental Surgery
                  (BDS) from a recognised dental college.
                  Admission is through NEET-UG.

Skills required:   Manual dexterity, attention to detail,
                   communication, scientific knowledge,
                   patience and problem-solving.

Job opportunities: Government hospitals,
                   private dental clinics,
                   dental colleges, research institutions
                   and independent dental practice.''')

            d=np.arange(2021,2026)
            values3=[1549792,1872343,2087462,2333297,2209318]
            values4=[870074,993069,1170484,1316275,1236232]

            plt.bar(d,values3,color='orange',width=0.25)
            plt.bar(d+0.25,values4,color='magenta',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Number of candidates')
            plt.title('NEET UG Participation')
            plt.legend(['Registered candidates','Qualified candidates'],
                       loc='upper right')
            plt.show()

            e=input('\nWould u like to know about the different specialisations in dentistry ')

            if e=='yes':
                print('''\nSome popular dental specialisations are:

                      1. Orthodontics: Correction of irregular teeth
                         and jaw alignment.
                      2. Oral Surgery: Surgical treatment of
                         conditions affecting the mouth and jaw.
                      3. Periodontics: Study of gums and
                         supporting structures of teeth.
                      4. Prosthodontics: Replacement of missing
                         teeth using artificial dental structures.
                      5. Paediatric Dentistry: Dental care for children.''')
            else:
                print('You should')

        elif a==3:
            print('''\nRequired Qualification: Bachelor's degree in
                  Biotechnology, Biological Sciences or a related field.
                  A Master's degree or PhD is often required for
                  advanced research positions.

Skills required:   Laboratory techniques, molecular biology,
                   analytical thinking, research,
                   problem-solving and scientific observation.

Job opportunities: Biotechnology companies,
                   pharmaceutical industries,
                   agricultural research centres,
                   research laboratories and
                   genetic engineering organisations.''')

            f=np.arange(2021,2026)
            values5=[12,15,18,22,26]
            values6=[5,7,9,12,15]

            plt.bar(f,values5,color='blue',width=0.25)
            plt.bar(f+0.25,values6,color='yellow',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Biotechnology Sector Growth')
            plt.legend(['Industry growth','Research growth'])
            plt.show()

            g=input('\nWould u like to explore the different branches of Biotechnology ')

            if g=='yes':
                print('''\nMajor branches of Biotechnology:

                      1. Medical Biotechnology: Development of
                         vaccines, medicines and diagnostic tools.
                      2. Agricultural Biotechnology: Improvement
                         of crops and agricultural productivity.
                      3. Industrial Biotechnology: Use of biological
                         processes in manufacturing.
                      4. Environmental Biotechnology: Biological
                         methods to address environmental problems.
                      5. Genetic Engineering: Modification of
                         genetic material for useful applications.''')
            else:
                print('You should')

        elif a==4:
            print('''\nRequired Qualification: Bachelor's degree in
                  Microbiology or Biological Sciences.
                  A Master's degree is beneficial for
                  specialised research positions.

Skills required:   Laboratory skills, observation,
                   research, analytical thinking,
                   attention to detail and data interpretation.

Job opportunities: Pharmaceutical companies,
                   food industries, hospitals,
                   diagnostic laboratories,
                   environmental agencies and
                   research institutions.''')

            h=np.arange(2021,2026)
            values7=[10,13,16,20,24]
            values8=[4,6,8,11,14]

            plt.bar(h,values7,color='purple',width=0.25)
            plt.bar(h+0.25,values8,color='green',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Microbiology Sector Growth')
            plt.legend(['Industry growth','Research growth'])
            plt.show()

            i=input('\nWould u like to know about the applications of Microbiology ')

            if i=='yes':
                print('''\nApplications of Microbiology:

                      1. Medical Microbiology: Study of
                         disease-causing microorganisms.
                      2. Food Microbiology: Study of microbes
                         involved in food production and spoilage.
                      3. Industrial Microbiology: Use of microbes
                         in industrial production.
                      4. Environmental Microbiology: Study of
                         microorganisms in ecosystems.
                      5. Agricultural Microbiology: Study of
                         microbes that influence soil and crops.''')
            else:
                print('You should')

        elif a==5:
            print('''\nRequired Qualification: Bachelor's degree in
                  Biochemistry, Chemistry or Biological Sciences.
                  A Master's degree or PhD is useful for
                  specialised research careers.

Skills required:   Analytical thinking, laboratory techniques,
                   knowledge of chemistry and biology,
                   research and problem-solving.

Job opportunities: Pharmaceutical companies,
                   hospitals, diagnostic laboratories,
                   biotechnology industries,
                   academic institutions and
                   scientific research centres.''')

            j=np.arange(2021,2026)
            values9=[11,14,17,21,25]
            values10=[4,6,9,12,16]

            plt.bar(j,values9,color='cyan',width=0.25)
            plt.bar(j+0.25,values10,color='red',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Biochemistry Sector Growth')
            plt.legend(['Industry growth','Research growth'])
            plt.show()

            k=input('\nWould u like to know about the applications of Biochemistry ')

            if k=='yes':
                print('''\nApplications of Biochemistry:

                      1. Medical Biochemistry: Understanding
                         diseases through chemical processes.
                      2. Clinical Biochemistry: Analysis of
                         blood and other biological samples.
                      3. Agricultural Biochemistry: Study of
                         chemical processes in plants and crops.
                      4. Nutritional Biochemistry: Study of
                         nutrients and metabolism.
                      5. Molecular Biology: Study of biological
                         molecules and their interactions.''')
            else:
                print('You should')

        elif a==6:
            print('''\nRequired Qualification: Bachelor's degree in
                  Pharmacy (B.Pharm), Pharmaceutical Sciences
                  or a related life science subject.
                  Higher studies in Pharmacology are useful
                  for research-based careers.

Skills required:   Scientific knowledge, laboratory skills,
                   analytical thinking, research,
                   attention to detail and data interpretation.

Job opportunities: Pharmaceutical companies,
                   drug development organisations,
                   clinical research organisations,
                   universities and research laboratories.''')

            l=np.arange(2021,2026)
            values11=[10,13,17,21,25]
            values12=[4,6,9,13,17]

            plt.bar(l,values11,color='orange',width=0.25)
            plt.bar(l+0.25,values12,color='pink',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Pharmacology Sector Growth')
            plt.legend(['Industry growth','Research growth'])
            plt.show()

            m=input('\nWould u like to know about the different areas of Pharmacology ')

            if m=='yes':
                print('''\nMajor areas of Pharmacology:

                      1. Clinical Pharmacology: Study of medicines
                         in humans.
                      2. Neuropharmacology: Study of drug effects
                         on the nervous system.
                      3. Toxicology: Study of harmful effects
                         of chemicals and substances.
                      4. Molecular Pharmacology: Study of drug
                         interactions at the molecular level.
                      5. Pharmacogenomics: Study of how genes
                         influence responses to medicines.''')
            else:
                print('You should')

        elif a==7:
            print('''\nRequired Qualification: Bachelor's degree in
                  Genetics, Biotechnology, Biological Sciences
                  or a related subject.
                  A Master's degree or PhD is generally required
                  for advanced research positions.

Skills required:   Molecular biology, analytical thinking,
                   laboratory techniques, research,
                   data interpretation and problem-solving.

Job opportunities: Genetic research laboratories,
                   biotechnology companies,
                   healthcare research centres,
                   pharmaceutical industries,
                   academic institutions and
                   genomics organisations.''')

            n=np.arange(2021,2026)
            values13=[9,12,16,21,27]
            values14=[3,5,8,12,17]

            plt.bar(n,values13,color='green',width=0.25)
            plt.bar(n+0.25,values14,color='blue',width=0.25)
            plt.xlabel('Year')
            plt.ylabel('Illustrative growth index')
            plt.title('Genetics Sector Growth')
            plt.legend(['Research growth','Industry growth'])
            plt.show()

            o=input('\nWould u like to explore the different branches of Genetics ')

            if o=='yes':
                print('''\nMajor branches of Genetics:

                      1. Human Genetics: Study of inheritance
                         and genetic variation in humans.
                      2. Molecular Genetics: Study of genes
                         at the molecular level.
                      3. Population Genetics: Study of genetic
                         variation within populations.
                      4. Medical Genetics: Study of genetic
                         disorders and their diagnosis.
                      5. Cytogenetics: Study of chromosomes
                         and their structure.''')
            else:
                print('You should')

        else:
            print('Invalid option! Please select a number between 1 and 7.')
    elif stream == '4':
        print('Showing u options related to Arts\n')

        print('''\t1. Lawyer: Lawyers provide legal advice,
              represent clients in courts and help
              people understand their legal rights.''')

        print('''\n\t2. Psychologist: Psychologists study
              human behaviour, emotions and mental
              processes to understand people.''')

        print('''\n\t3. Journalist: Journalists collect,
              investigate and report news and
              information through different media.''')

        print('''\n\t4. Civil Servant: Civil servants work
              in government departments and help
              implement public policies and schemes.''')

        print('''\n\t5. Graphic Designer: Graphic designers
              create visual content, illustrations,
              advertisements and digital designs.''')

        print('''\n\t6. Historian: Historians study past events,
              historical records, cultures and
              civilisations to understand history.''')

        print('''\n\t7. Economist: Economists study financial
              systems, markets, employment and
              economic policies.''')

        a=int(input('\nTo know further about a field select the particular option '))

        if a==1:
            print('''\nRequired Qualification: 5-year integrated
                  BA LLB or BBA LLB degree after Class 12th.
                  Students can appear for CLAT, AILET
                  or other applicable entrance examinations.

Skills required:   Communication, logical reasoning,
                   analytical thinking, research,
                   confidence and problem-solving.

Job opportunities: Law firms, corporate companies,
                   courts, legal consultancies,
                   government organisations
                   and independent legal practice.''')

            b=np.arange(2021,2026)
            values1=[5,7,9,12,15]
            plt.plot(b,values1)
            plt.title('Illustrative Legal Sector Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(b)
            plt.show()

            c=input('\nWould u like to explore different branches of Law ')

            if c=='yes':
                print('''\nMajor branches of Law:

                      1. Corporate Law: Deals with business
                         companies and corporate regulations.
                      2. Criminal Law: Deals with criminal
                         offences and legal proceedings.
                      3. Constitutional Law: Deals with
                         constitutional rights and government.
                      4. Civil Law: Deals with disputes
                         between individuals and organisations.
                      5. Intellectual Property Law: Protects
                         inventions, trademarks and copyrights.''')
            else:
                print('You should')

        elif a==2:
            print('''\nRequired Qualification: Bachelor's degree
                  in Psychology followed by a Master's degree
                  for advanced professional opportunities.

Skills required:   Empathy, communication,
                   observation, research,
                   patience and analytical thinking.

Job opportunities: Hospitals, schools,
                   counselling centres,
                   research institutions,
                   rehabilitation centres and
                   corporate organisations.''')

            d=np.arange(2021,2026)
            values2=[6,8,11,14,18]
            plt.bar(d,values2,color='purple',width=0.40)
            plt.title('Illustrative Psychology Sector Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(d)
            plt.show()

            e=input('\nWould u like to explore different branches of Psychology ')

            if e=='yes':
                print('''\nMajor branches of Psychology:

                      1. Clinical Psychology: Study of
                         psychological disorders.
                      2. Educational Psychology: Study of
                         learning and educational development.
                      3. Forensic Psychology: Application of
                         psychology in the legal system.
                      4. Counselling Psychology: Helps people
                         deal with personal and emotional issues.
                      5. Industrial Psychology: Study of
                         human behaviour in workplaces.''')
            else:
                print('You should')

        elif a==3:
            print('''\nRequired Qualification: Bachelor's degree
                  in Journalism, Mass Communication,
                  English or a related discipline.

Skills required:   Communication, writing,
                   creativity, research,
                   observation and confidence.

Job opportunities: News channels, newspapers,
                   digital media companies,
                   publishing houses, radio stations
                   and news agencies.''')

            f=np.arange(2021,2026)
            values3=[7,9,12,15,19]
            plt.plot(f,values3)
            plt.title('Illustrative Media Sector Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(f)
            plt.show()

            g=input('\nWould u like to explore different types of Journalism ')

            if g=='yes':
                print('''\nMajor types of Journalism:

                      1. Investigative Journalism.
                      2. Sports Journalism.
                      3. Political Journalism.
                      4. Business Journalism.
                      5. Digital Journalism.
                      6. Broadcast Journalism.''')
            else:
                print('You should')

        elif a==4:
            print('''\nRequired Qualification: Graduation in
                  any recognised discipline.
                  Students can appear for the UPSC
                  Civil Services Examination after
                  completing their graduation.

Skills required:   General knowledge, communication,
                   logical reasoning, leadership,
                   decision-making and analytical thinking.

Job opportunities: Indian Administrative Service (IAS),
                   Indian Police Service (IPS),
                   Indian Foreign Service (IFS)
                   and other government services.''')

            h=np.arange(2021,2026)
            values4=[8,10,12,15,18]
            plt.bar(h,values4,color='orange',width=0.40)
            plt.title('Illustrative Civil Services Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(h)
            plt.show()

            i=input('\nWould u like to know about different Civil Services ')

            if i=='yes':
                print('''\nMajor Civil Services:

                      1. IAS: Indian Administrative Service.
                      2. IPS: Indian Police Service.
                      3. IFS: Indian Foreign Service.
                      4. IRS: Indian Revenue Service.
                      5. IAAS: Indian Audit and Accounts Service.''')
            else:
                print('You should')

        elif a==5:
            print('''\nRequired Qualification: Bachelor's degree
                  or diploma in Graphic Design,
                  Visual Communication or a related field.
                  Students can also develop skills through
                  professional design courses.

Skills required:   Creativity, visualisation,
                   colour understanding, communication,
                   imagination and technical skills.

Job opportunities: Advertising agencies,
                   design studios, media companies,
                   IT companies, publishing houses
                   and freelance design projects.''')

            j=np.arange(2021,2026)
            values5=[7,10,13,17,22]
            plt.bar(j,values5,color='pink',width=0.40)
            plt.title('Illustrative Design Sector Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(j)
            plt.show()

            k=input('\nWould u like to explore different areas of Graphic Design ')

            if k=='yes':
                print('''\nMajor areas of Graphic Design:

                      1. Logo Design.
                      2. UI/UX Design.
                      3. Brand Identity Design.
                      4. Packaging Design.
                      5. Advertising Design.
                      6. Motion Graphics.''')
            else:
                print('You should')

        elif a==6:
            print('''\nRequired Qualification: Bachelor's degree
                  in History, Archaeology or a related subject.
                  A Master's degree or PhD can be useful
                  for research and academic careers.

Skills required:   Research, observation,
                   analytical thinking,
                   communication, writing
                   and historical knowledge.

Job opportunities: Museums, universities,
                   archaeological departments,
                   research institutions,
                   heritage organisations
                   and historical archives.''')

            l=np.arange(2021,2026)
            values6=[5,7,9,12,15]
            plt.plot(l,values6)
            plt.title('Illustrative Historical Research Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(l)
            plt.show()

            m=input('\nWould u like to explore different areas of History ')

            if m=='yes':
                print('''\nMajor areas of History:

                      1. Ancient History.
                      2. Medieval History.
                      3. Modern History.
                      4. Archaeology.
                      5. Cultural History.
                      6. Art History.''')
            else:
                print('You should')

        elif a==7:
            print('''\nRequired Qualification: Bachelor's degree
                  in Economics followed by a Master's degree
                  for advanced research opportunities.

Skills required:   Mathematics, statistics,
                   logical reasoning, research,
                   analytical thinking and problem-solving.

Job opportunities: Banks, financial institutions,
                   government departments,
                   research organisations,
                   economic consultancies
                   and international organisations.''')

            n=np.arange(2021,2026)
            values7=[8,11,14,18,23]
            plt.bar(n,values7,color='cyan',width=0.40)
            plt.title('Illustrative Economics Sector Growth')
            plt.xlabel('Year')
            plt.ylabel('Growth Index')
            plt.xticks(n)
            plt.show()

            o=input('\nWould u like to explore different branches of Economics ')

            if o=='yes':
                print('''\nMajor branches of Economics:

                      1. Microeconomics.
                      2. Macroeconomics.
                      3. International Economics.
                      4. Development Economics.
                      5. Behavioural Economics.
                      6. Financial Economics.''')
            else:
                print('You should')

        else:
            print('Invalid option! Please select a number between 1 and 7.')
    else:
        print('pls select an option between 1-4')
elif choice == '2':
    print('okay')
else:
    print('Are U Dumb')
