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

choice=input('''Would u want to discover potential career
options acoording to Your 
        1. Stream 
        OR
        2. Best Skill
        ''')
if choice == '1':
    print('Okay')
    stream=input('''Pls select the stream you have chosen :- 
            1. PCM
            2. PCB
            3. Commerce
            4. Humanities
            ''')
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
        a=int(input('\nTo know further about a field select the particular option between 1-7  '))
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
            print('''\nAlthough it is a very underrated option 
                      but it still produces a higher yield than
                      most mainstream options''')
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
          
        elif a==3:
            print('''\nRequired qualification: Bachelor's degree in Finance,
                   Commerce, Economics or Accounting. CFA or other
                   finance certifications can improve
                   career prospects.

Skills required:   Financial knowledge, analytical thinking,
                   Excel, communication, research and problem-solving.

Job opportunities: Banks, investment firms, insurance companies,
                   financial consultancies, multinational 
                   corporations and stock market''')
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
                   government organisations and independent''')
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
            
            print('''\nOnly experienced worker of other
 sector migrate here after gaining alot of experience
 in their repective field , competitive atmosphere 
 is absent but only few people are able to 
 actually pursue this''')
        else:
            print('you should')
        comm=pd.read_csv(r'D:\hi.csv')    
        print(comm)
        T=np.arange(7)
        careers=['Actuary','C.A.','Financial Analyst'
                 ,'Company Secretary','Forensic Accountant',
                 'Investment Banker','Private Equity',]
        values1=[85,88,82,80,75,78,70]
        values2=[8,25,18,12,7,17,13]
        plt.bar(T,values1,width=0.25,color='cyan')
        plt.bar(T+0.25,values2,width=0.25,color='green')
        plt.xlabel('Career Options')
        plt.ylabel('People(in Thousands')
        plt.xticks(T,careers,rotation=90)
        plt.title('Employment')
        plt.legend(['Students who took these fields','Students who are employed'],
                   loc='upper right')
        plt.show()
        U=input('\n\nWould u like to see How much change has occured in students interests  ')
        if U=='yes':
            v=pd.read_csv(r'D:\commerce preference.csv')
            print('\n\n   No. of Students who preferred these streams')
            print(v)
            df1=pd.DataFrame({'Actuary':[8,8,9],
                              'Chartered Accountant':[25,24,23],
                              'Financial Analyst':[18,19,20],
                              'Company Secretary':[12,12,11],
                              'Forensic Accountant':[7,8,8],
                              'Investment Banker':[17,16,16],
                              'Private Equity Professional':[13,13,13]},
                             index=[2024,2025,2026])
            colors=['r','b','orange','cyan','purple','g','black']
            df1.plot(color=colors,marker='o')
            plt.xticks([2024,2025,2026])
            plt.xlabel('Year')
            plt.ylabel('No of Students(Thousands')
            plt.title('Students preference')
            plt.legend(loc='upper right')
            plt.show()
        else:
            print('\nU should')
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
   p=int(input(''''Among these, choose ur best skills:
1.Logical reasoning

2.Research and Observation

3.Creatvity

4.Communication

5.Business Aptitude 

    '''))
   if choice == '1':
           print("As your imply that your logical reasoning skill are good. "
                 "So, I would like to suggest you to indulge a career that utilizes your this potential excellently, which are as follows:-")
           print('''\t1. Data Science  and data analytics : Collecting, analysing and interpreting large amounts of data to identify patterns,
                 solve problems, predict trends and support better decision-making.''')
           print('''\n\t2.Management Consulting : Helping businesses and organisations identify problems,
                 improve their performance, make strategic decisions and develop effective solutions to complex challenges. ''')
           print('''\n\t3.Economics and Policy Research : Studying economic problems, market behaviour, government policies 
                 and social issues to understand their impact and develop effective solutions.''')
           print('''\n\t4.Financial Analysis and Investment Research : Studying companies, financial markets
                 and investment opportunities to evaluate financial performance, understand risks and support investment decisions.''')
           print('''\n\t5.Law and Legal Research : Studying laws, interpreting legal provisions, analysing disputes and evidence,
                 and helping individuals or organisations understand and resolve legal issues.''')
           s=int(input('\n\nTo know further about a field select the particular option from 1 to 5 '))
           if s==1:
               print('''\n\nRole of logical reasoning: Identifying patterns, connecting information,
                     testing assumptions and drawing meaningful conclusions from complex datasets. 
                     \nCareer opportunities: Data Analyst, Data Scientist, Business Intelligence Analyst, 
                     Data Engineer and Machine Learning Specialist.
                     \nStream requirement: Not universally restricted to one stream, but Mathematics is highly beneficial,
                     and many technical undergraduate programmes require Mathematics in Class 12.''')
           elif s==2:
               print('''\nRole of logical reasoning: Analysing situations, identifying the root cause of problems, comparing alternatives, 
                     evaluating risks and developing practical strategies. 
                     \nCareer opportunities: Management Consultant, Strategy Consultant, Business Analyst, Operations Consultant and Corporate Strategy Analyst.
                     \nStream requirement: No specific stream is universally mandatory. Students from Science, Commerce and Humanities can enter this field.''')
           elif s==3:
               print('''\nRole of logical reasoning:Analysing economic situations, interpreting data, evaluating policies 
                     and predicting the possible consequences of decisions.
                     \nCareer opportunities: Economic Researcher, Policy Analyst, Economist, Public Policy Consultant and Research Associate.
                     \nStream requirement:Not universally restricted to one stream, although Mathematics is required or strongly preferred for many quantitative economics programmes.''')
           elif s==4:
             print('''\nRole of logical reasoning:Comparing financial information, identifying trends, evaluating risks and rewards, and making evidence-based financial decisions.
                   \nCareer opportunities: Financial Analyst, Investment Research Analyst, Equity Research Analyst, Portfolio Analyst and Risk Analyst.
                   \nStream requirement:Multiple streams can lead to this field. Commerce is advantageous, but Mathematics and analytical skills are particularly useful.''')   
           elif s==5:
             print('''\nRole of logical reasoning:Examining arguments, identifying contradictions, interpreting evidence, evaluating different perspectives and constructing logically sound conclusions.
              \nCareer opportunities: Lawyer, Legal Researcher, Corporate Legal Advisor, Judicial Services Officer and Legal Consultant.
              \nStream requirement:Open to students from Science, Commerce and Humanities. No particular Class 12 stream is universally required for the five-year integrated law route.''')
           else:
               print('Invalid option! Please select a number between 1 and 5.')
   elif p==2:

     print("As your responses indicate that you have good research and observation skills, "
           "I would like to suggest careers that involve investigating, analysing "
           "and interpreting information across different fields, which are as follows:-")

     print('''

     1. Scientific Research: Conducting experiments, studying natural phenomena,
     analysing scientific information and developing new knowledge.

     2. Economic and Policy Research: Studying economic conditions, government
     policies, social issues and their impact on society.

     3. Business and Market Research: Analysing consumer behaviour, market trends,
     business performance and industry developments to support decision-making.

     4. Historical and Archaeological Research: Investigating historical events,
     studying ancient civilisations, examining archaeological evidence and
     understanding the development of human societies.

     5. Social Science and Behavioural Research: Studying human behaviour,
     social relationships, cultural patterns and psychological processes.
     ''')


     s = int(input(
         '\nTo know further about a field, select the particular option from 1 to 5: '))


     if s == 1:
         print('''
         SCIENTIFIC RESEARCH

         Role of research:
         Investigating scientific questions, conducting experiments,
         observing phenomena, analysing results and developing new theories
         or discoveries.

         Career opportunities:
         Research Scientist, Biotechnologist, Microbiologist,
         Physicist, Chemist, Geneticist and Biomedical Researcher.

         Suitable streams:
         PCB: Biotechnology, microbiology, genetics and biomedical research.
         PCM: Physics, chemistry, mathematics and space research.
         PCMB: A combination of biological and physical sciences.

         Educational pathways:
         BSc, BS, Integrated MSc or other relevant undergraduate programmes,
         followed by postgraduate study and research qualifications.
         ''')

     elif s == 2:
         print('''
         ECONOMIC AND POLICY RESEARCH

         Role of research:
         Studying economic conditions, analysing government policies,
         examining social problems and evaluating their consequences.

         Career opportunities:
         Economic Researcher, Policy Analyst, Economist,
         Public Policy Researcher and Development Research Associate.

         Suitable streams:
         Commerce: Economics, finance and business-related research.
         Humanities: Political science, sociology and public policy research.
         Science: Can also enter through suitable undergraduate programmes.

         Educational pathways:
         BA/BSc Economics, Political Science, Sociology or related degrees,
         followed by postgraduate specialisation.

         Note: Mathematics is required or strongly preferred by many
         quantitative economics programmes.
         ''')

     elif s == 3:
         print('''
         BUSINESS AND MARKET RESEARCH

         Role of research:
         Investigating consumer preferences, analysing market trends,
         studying competitors and interpreting business data.

         Career opportunities:
         Market Research Analyst, Business Research Analyst,
         Consumer Behaviour Researcher, Financial Research Analyst
         and Business Intelligence Analyst.

         Suitable streams:
         Commerce: Business, finance and market research.
         Humanities: Consumer behaviour and social research.
         Science: Data-oriented and analytical research pathways.

         Educational pathways:
         BBA, BCom, Economics or relevant undergraduate programmes,
         followed by specialisation in market research or analytics.
         ''')

     elif s == 4:
         print('''
         HISTORICAL AND ARCHAEOLOGICAL RESEARCH

         Role of research:
         Investigating historical events, examining ancient records,
         studying archaeological remains and interpreting evidence
         to understand past societies.

         Career opportunities:
         Historian, Archaeologist, Epigraphist, Archivist,
         Museum Researcher and Heritage Researcher.

         Suitable streams:
         Humanities: History, archaeology and heritage studies.
         Science: Scientific archaeology, conservation and material analysis.
         Commerce: Historical economic and trade research.

         Educational pathways:
         BA History, Archaeology or related degrees,
         followed by postgraduate specialisation.
         ''')

     elif s == 5:
         print('''
         SOCIAL SCIENCE AND BEHAVIOURAL RESEARCH

         Role of research:
         Studying human behaviour, social institutions, cultural patterns,
         public opinion and psychological processes through systematic
         observation and research.

         Career opportunities:
         Social Researcher, Sociologist, Psychologist,
         Behavioural Researcher, Anthropological Researcher
         and Research Associate.

         Suitable streams:
         Humanities: Sociology, psychology and anthropology.
         Science: Psychology, neuroscience and behavioural science.
         Commerce: Consumer behaviour and organisational research.

         Educational pathways:
         BA/BSc Psychology, Sociology, Anthropology or related degrees,
         followed by postgraduate specialisation where required.
         ''')
   elif p == 3:

    print("As your responses indicate that your communication skills are good. "
          "So, I would like to suggest careers that utilise your ability to "
          "express ideas, interact with people, convey information and build "
          "strong professional relationships, which are as follows:-")

    print('''\t1. Journalism and Mass Communication: Gathering information,
          reporting news, conducting interviews and communicating important
          information through newspapers, television and digital media.''')

    print('''\n\t2. Public Relations and Corporate Communication: Managing communication
          between organisations and the public, building a positive image
          and maintaining professional relationships.''')

    print('''\n\t3. Teaching and Education: Explaining concepts, sharing knowledge,
          interacting with students and developing effective learning
          experiences through clear communication.''')

    print('''\n\t4. Marketing and Sales: Promoting products and services, interacting
          with customers, presenting ideas and convincing people through
          effective verbal and written communication.''')

    print('''\n\t5. Law and Civil Services: Presenting arguments, communicating
          with people, interpreting information, participating in discussions
          and representing individuals or public interests.''')

    s = int(input('\nTo know further about a field select the particular option from 1 to 5 '))

    if s == 1:
        print('''\nRole of communication: Gathering information, conducting interviews,
              presenting news and conveying important information clearly and accurately.

              \nCareer opportunities: News Reporter, News Anchor, Journalist,
              Editor, Content Writer and News Correspondent.

              \nStream requirement: Open to students from Science, Commerce and Humanities.
              A degree in Journalism and Mass Communication is a common pathway.''')

    elif s == 2:
        print('''\nRole of communication: Building relationships between organisations
              and the public, managing public image and communicating organisational
              information effectively.

              \nCareer opportunities: Public Relations Officer, PR Specialist,
              Corporate Communication Manager, Media Relations Officer
              and Public Affairs Executive.

              \nStream requirement: Open to students from Science, Commerce and Humanities.
              Degrees in Public Relations, Mass Communication or related fields are useful.''')

    elif s == 3:
        print('''\nRole of communication: Explaining concepts, sharing knowledge,
              interacting with students and making learning easier through
              effective verbal and written communication.

              \nCareer opportunities: School Teacher, Professor, Lecturer,
              Educational Consultant and Academic Coordinator.

              \nStream requirement: Depends on the subject and teaching level.
              Relevant graduation and professional teaching qualifications
              such as B.Ed. may be required.''')

    elif s == 4:
        print('''\nRole of communication: Presenting products and services,
              understanding customer needs, convincing potential customers
              and developing strong business relationships.

              \nCareer opportunities: Marketing Executive, Sales Manager,
              Brand Manager, Business Development Executive and
              Digital Marketing Specialist.

              \nStream requirement: Open to students from Science, Commerce and Humanities.
              Degrees in Marketing, Business Administration or related fields are useful.''')

    elif s == 5:
        print('''\nRole of communication: Presenting arguments, interpreting laws,
              participating in discussions, expressing opinions and communicating
              effectively while serving individuals and society.

              \nCareer opportunities: Lawyer, Advocate, Civil Servant,
              Legal Advisor, Public Prosecutor and Legal Consultant.

              \nStream requirement: Law is open to students from all three streams.
              Students can pursue a 5-year integrated LLB after Class 12.
              Civil services generally require a recognised bachelor's degree.''')

    else:
        print('Invalid option! Please select a number between 1 and 5.')
   elif p==4:

    print("As your responses indicate that your creative skills are good. "
          "So, I would like to suggest careers that utilise your imagination, "
          "innovation and ability to develop original ideas, which are as follows:-")

    print('''\t1. Graphic and Communication Design: Creating visual concepts, illustrations,
          logos, advertisements and digital designs to communicate ideas effectively.''')

    print('''\n\t2. Architecture and Interior Design: Designing buildings, planning spaces,
          developing innovative structures and creating functional and attractive environments.''')

    print('''\n\t3. Media and Content Creation: Developing original content, storytelling,
          filmmaking, photography and producing engaging digital media.''')

    print('''\n\t4. Product and Industrial Design: Developing innovative product ideas,
          improving existing products and creating practical and user-friendly designs.''')

    print('''\n\t5. Creative Writing and Performing Arts: Expressing imagination through writing,
          storytelling, theatre, music, acting and other forms of artistic expression.''')


    s=int(input('\nTo know further about a field select the particular option from 1 to 5 '))


    if s==1:
        print('''\nRole of creativity: Developing original visual concepts, combining colours,
              typography and illustrations, and creating attractive designs to communicate messages.

              \nCareer opportunities: Graphic Designer, UI/UX Designer, Illustrator,
              Brand Designer and Visual Communication Designer.

              \nStream requirement: Open to students from Science, Commerce and Humanities.
              Fine Arts and design-related subjects can be beneficial. ''')

    elif s==2:
        print('''\nRole of creativity: Designing innovative structures, planning functional spaces,
              developing architectural concepts and combining aesthetics with practicality.

              \nCareer opportunities: Architect, Interior Designer, Landscape Designer,
              Urban Designer and Architectural Consultant.

              \nStream requirement: PCM is generally required for BArch admission in India,
              subject to the applicable eligibility criteria. Interior Design has more flexible stream requirements.''')

    elif s==3:
        print('''\nRole of creativity: Developing original ideas, creating engaging stories,
              producing visual content and presenting information in interesting ways.

              \nCareer opportunities: Content Creator, Filmmaker, Video Editor,
              Photographer, Animator and Media Producer.

              \nStream requirement: Open to students from Science, Commerce and Humanities.
              Communication and artistic skills are particularly useful.''')

    elif s==4:
        print('''\nRole of creativity: Developing new product concepts, designing prototypes,
              improving product functionality and finding innovative solutions to everyday problems.

              \nCareer opportunities: Product Designer, Industrial Designer,
              Automotive Designer, Furniture Designer and Design Researcher.

              \nStream requirement: Open to students from different streams, depending on the
              design programme. PCM can be beneficial for technical and engineering-based design.''')

    elif s==5:
        print('''\nRole of creativity: Expressing original thoughts, developing stories,
              creating characters and communicating emotions through artistic performances.

              \nCareer opportunities: Author, Scriptwriter, Screenwriter, Theatre Artist,
              Creative Writer and Performing Artist.

              \nStream requirement: Open to students from Science, Commerce and Humanities.
              Literature, languages and performing arts can provide a useful foundation.''')

    else:
        print('Invalid option! Please select a number between 1 and 5.')
    
   elif p==5:

    print("As your responses indicate that your aptitude and analytical skills are good. "
          "So, I would like to suggest careers that utilise your logical reasoning, "
          "problem-solving and critical thinking abilities, which are as follows:-")

    print('''\t1. Data Science and Analytics: Analysing complex data, identifying patterns,
          interpreting information and making data-driven decisions.''')

    print('''\n\t2. Computer Science and Software Development: Applying logical reasoning,
          computational thinking and problem-solving to develop software and technological solutions.''')

    print('''\n\t3. Research and Scientific Investigation: Investigating complex questions,
          conducting experiments, analysing evidence and developing new discoveries.''')

    print('''\n\t4. Engineering and Technological Innovation: Applying mathematical and scientific
          principles to design, develop and improve machines, structures and technologies.''')

    print('''\n\t5. Law and Criminal Investigation: Examining evidence, analysing situations,
          identifying inconsistencies and using logical reasoning to solve complex problems.''')


    s=int(input('\nTo know further about a field select the particular option from 1 to 5 '))


    if s==1:
        print('''\nRole of aptitude: Analysing large datasets, identifying patterns,
              interpreting numerical information and using statistical methods to solve problems.

              \nCareer opportunities: Data Analyst, Data Scientist, Business Intelligence Analyst,
              Data Engineer and Quantitative Analyst.

              \nStream requirement: Open to students from different streams, depending on the
              course and institution. Mathematics and statistics are particularly beneficial.''')

    elif s==2:
        print('''\nRole of aptitude: Applying logical reasoning, computational thinking
              and problem-solving skills to develop algorithms, solve technical problems and create software.

              \nCareer opportunities: Software Developer, Software Engineer,
              Web Developer, App Developer and Systems Analyst.

              \nStream requirement: Open to students from different streams, depending on
              the course and institution. Mathematics is required for several technical and engineering programmes.''')

    elif s==3:
        print('''\nRole of aptitude: Investigating unanswered questions, analysing evidence,
              identifying patterns and developing logical explanations through research and experimentation.

              \nCareer opportunities: Scientific Researcher, Research Analyst,
              Laboratory Researcher, Environmental Researcher and Research Scientist.

              \nStream requirement: Depends on the research field and academic qualification.
              Science is generally required for scientific research, while social science research
              is open to students from different backgrounds.''')

    elif s==4:
        print('''\nRole of aptitude: Applying logical reasoning, mathematical calculations
              and problem-solving abilities to design innovative solutions and improve existing technologies.

              \nCareer opportunities: Mechanical Engineer, Civil Engineer,
              Electrical Engineer, Robotics Engineer and Aerospace Engineer.

              \nStream requirement: PCM is generally required for engineering degree
              programmes in India, subject to applicable admission criteria.''')

    elif s==5:
        print('''\nRole of aptitude: Examining evidence, identifying contradictions,
              analysing complex situations and developing logical arguments to solve problems.

              \nCareer opportunities: Lawyer, Criminal Lawyer, Legal Consultant,
              Criminal Investigator and Forensic Analyst.

              \nStream requirement: Law is open to students from Science, Commerce and Humanities.
              Forensic science generally requires a relevant science background, depending on the course.''')

    else:
        print('Invalid option! Please select a number between 1 and 5.')
    

   else:
       print("")

else:
    print('Are U Dumb')
