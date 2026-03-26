from django.core.management.base import BaseCommand
from allocation.models import BusRoute, Student, BusConfig

class Command(BaseCommand):
    help = 'Populate database with realistic data for 7 routes'

    def handle(self, *args, **options):
        # Clear existing data
        BusRoute.objects.all().delete()
        Student.objects.all().delete()
        
        # Create 7 main routes with realistic boarding points
        routes_data = [
            {
                'main_route': 'Azhinjialm',
                'sub_routes': 'Azhinjialm, Kuttichira, Palayam'
            },
            {
                'main_route': 'Feroke',
                'sub_routes': 'Feroke, Ramanattukara, Cheruvannur'
            },
            {
                'main_route': 'Calicut',
                'sub_routes': 'Calicut, Mavoor, Koyilandy'
            },
            {
                'main_route': '11th Mile',
                'sub_routes': '11th Mile, Thamarassery, Koduvally'
            },
            {
                'main_route': 'Kondotty',
                'sub_routes': 'Kondotty, Malappuram, Perinthalmanna'
            },
            {
                'main_route': 'Edavannapara',
                'sub_routes': 'Edavannapara, Mukkam, Thiruvambady'
            },
            {
                'main_route': 'Vatakara',
                'sub_routes': 'Vatakara, Nadapuram, Kuttiady'
            }
        ]
        
        # Create routes
        for route_data in routes_data:
            BusRoute.objects.create(
                main_route=route_data['main_route'],
                sub_routes=route_data['sub_routes']
            )
        
        # Realistic student data with varying numbers per route
        students_data = [
            # Azhinjialm Route - 45 students
            {'name': 'Rahul Kumar', 'dept': 'BCA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Priya Sharma', 'dept': 'BCA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Amit Patel', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Sneha Reddy', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Vikram Singh', 'dept': 'BBA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Anjali Verma', 'dept': 'BBA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Rohan Gupta', 'dept': 'B.COM', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Kavya Nair', 'dept': 'B.COM', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Arjun Mehta', 'dept': 'BCA', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Divya Iyer', 'dept': 'BCA', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Karthik Nair', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Meera Das', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Suresh Kumar', 'dept': 'BBA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Lakshmi Menon', 'dept': 'BBA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Arun Raj', 'dept': 'B.COM', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Deepa Krishnan', 'dept': 'B.COM', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Manoj Kumar', 'dept': 'BCA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Sruthi Pillai', 'dept': 'BCA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Naveen Babu', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Reshma Thomas', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Ravi Kumar', 'dept': 'BBA', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Sita Nair', 'dept': 'BBA', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Gita Sharma', 'dept': 'B.COM', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Aditi Patel', 'dept': 'B.COM', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Kiran Singh', 'dept': 'BCA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Neha Verma', 'dept': 'BCA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Rohit Gupta', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Pooja Mehta', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Arjun Das', 'dept': 'BBA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Meera Iyer', 'dept': 'BBA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Vikash Nair', 'dept': 'B.COM', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Shreya Das', 'dept': 'B.COM', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Rajesh Kumar', 'dept': 'BCA', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Kavitha Menon', 'dept': 'BCA', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Sunil Pillai', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Deepika Raj', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Anil Thomas', 'dept': 'BBA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Priyanka Kumar', 'dept': 'BBA', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Manoj Nair', 'dept': 'B.COM', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Swathi Das', 'dept': 'B.COM', 'year': '2', 'boarding': 'Kuttichira'},
            {'name': 'Ravi Krishnan', 'dept': 'BCA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Anjana Babu', 'dept': 'BCA', 'year': '3', 'boarding': 'Palayam'},
            {'name': 'Nithin Pillai', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Sreeya Menon', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Azhinjialm'},
            {'name': 'Vishnu Kumar', 'dept': 'BBA', 'year': '2', 'boarding': 'Kuttichira'},
            
            # Feroke Route - 38 students
            {'name': 'Akash Nair', 'dept': 'BCA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Bhavana Pillai', 'dept': 'BCA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Chetan Kumar', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Diya Sharma', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Eshan Patel', 'dept': 'BBA', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Fathima Nair', 'dept': 'BBA', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Gautam Singh', 'dept': 'B.COM', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Haritha Menon', 'dept': 'B.COM', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Irfan Ahmed', 'dept': 'BCA', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Jyoti Verma', 'dept': 'BCA', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Kiran Das', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Latha Iyer', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Mohan Kumar', 'dept': 'BBA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Nisha Pillai', 'dept': 'BBA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Omar Ali', 'dept': 'B.COM', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Preethi Nair', 'dept': 'B.COM', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Qasim Khan', 'dept': 'BCA', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Radha Krishna', 'dept': 'BCA', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Sachin Tendulkar', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Tanya Sharma', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Uday Kumar', 'dept': 'BBA', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Vidya Balan', 'dept': 'BBA', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Wasim Akram', 'dept': 'B.COM', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Xavi Hernandez', 'dept': 'B.COM', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Yash Chopra', 'dept': 'BCA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Zara Khan', 'dept': 'BCA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Aarav Patel', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Bhumi Pednekar', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Chirag Paswan', 'dept': 'BBA', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Deepti Naval', 'dept': 'BBA', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Ekta Kapoor', 'dept': 'B.COM', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Farhan Akhtar', 'dept': 'B.COM', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Genelia DSouza', 'dept': 'BCA', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Hrithik Roshan', 'dept': 'BCA', 'year': '2', 'boarding': 'Ramanattukara'},
            {'name': 'Ileana DCruz', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Jacqueline Fernandez', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Cheruvannur'},
            {'name': 'Kartik Aaryan', 'dept': 'BBA', 'year': '1', 'boarding': 'Feroke'},
            {'name': 'Lara Dutta', 'dept': 'BBA', 'year': '1', 'boarding': 'Feroke'},
            
            # Calicut Route - 52 students
            {'name': 'Madhuri Dixit', 'dept': 'BCA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Nana Patekar', 'dept': 'BCA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Om Puri', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Preity Zinta', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Qayamat Singh', 'dept': 'BBA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Rani Mukerji', 'dept': 'BBA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Shahid Kapoor', 'dept': 'B.COM', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Tabu Hashmi', 'dept': 'B.COM', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Urmila Matondkar', 'dept': 'BCA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Vivek Oberoi', 'dept': 'BCA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Warina Hussain', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Ximena Navarrete', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Yami Gautam', 'dept': 'BBA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Zayed Khan', 'dept': 'BBA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Abhay Deol', 'dept': 'B.COM', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Bipasha Basu', 'dept': 'B.COM', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Celina Jaitly', 'dept': 'BCA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Dino Morea', 'dept': 'BCA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Esha Deol', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Fardeen Khan', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Gul Panag', 'dept': 'BBA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Himesh Reshammiya', 'dept': 'BBA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Irrfan Khan', 'dept': 'B.COM', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Jimmy Shergill', 'dept': 'B.COM', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Kangana Ranaut', 'dept': 'BCA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Lara Dutta', 'dept': 'BCA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Mallika Sherawat', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Neil Nitin Mukesh', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Onir Filmmaker', 'dept': 'BBA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Prachi Desai', 'dept': 'BBA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Quentin Tarantino', 'dept': 'B.COM', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Riteish Deshmukh', 'dept': 'B.COM', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Soha Ali Khan', 'dept': 'BCA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Tusshar Kapoor', 'dept': 'BCA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Urvashi Sharma', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Vidya Balan', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Warwick Davis', 'dept': 'BBA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Xander Berkeley', 'dept': 'BBA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Yash Raj Films', 'dept': 'B.COM', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Zeenat Aman', 'dept': 'B.COM', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Arshad Warsi', 'dept': 'BCA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Boman Irani', 'dept': 'BCA', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Cyrus Broacha', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Dia Mirza', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Emraan Hashmi', 'dept': 'BBA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Freida Pinto', 'dept': 'BBA', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Govinda Ahuja', 'dept': 'B.COM', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Hema Malini', 'dept': 'B.COM', 'year': '3', 'boarding': 'Koyilandy'},
            {'name': 'Isha Koppikar', 'dept': 'BCA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Jackie Shroff', 'dept': 'BCA', 'year': '1', 'boarding': 'Calicut'},
            {'name': 'Kareena Kapoor', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mavoor'},
            {'name': 'Lisa Haydon', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mavoor'},
            
            # 11th Mile Route - 29 students
            {'name': 'Mahesh Babu', 'dept': 'BCA', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Nayanthara South', 'dept': 'BCA', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Ojas Rajani', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Prabhas Raju', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Qadri Haider', 'dept': 'BBA', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Rashmika Mandanna', 'dept': 'BBA', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Samantha Ruth', 'dept': 'B.COM', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Tamannaah Bhatia', 'dept': 'B.COM', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Upendra Rao', 'dept': 'BCA', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Vijay Thalapathy', 'dept': 'BCA', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Wajid Khan', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Xavier Samuel', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Yash KGF', 'dept': 'BBA', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Zarina Wahab', 'dept': 'BBA', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Allu Arjun', 'dept': 'B.COM', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Bhavana Menon', 'dept': 'B.COM', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Chiranjeevi Konidela', 'dept': 'BCA', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Deepika Padukone', 'dept': 'BCA', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Eesha Rebba', 'dept': 'BSc CS', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Fahadh Faasil', 'dept': 'BSc CS', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Genelia DSouza', 'dept': 'BBA', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Hansika Motwani', 'dept': 'BBA', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Ileana DCruz', 'dept': 'B.COM', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Jyothika Saravanan', 'dept': 'B.COM', 'year': '3', 'boarding': 'Koduvally'},
            {'name': 'Kajal Aggarwal', 'dept': 'BCA', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Lakshmi Manchu', 'dept': 'BCA', 'year': '1', 'boarding': '11th Mile'},
            {'name': 'Mammootty Muhammed', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Nazriya Nazim', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Thamarassery'},
            {'name': 'Oviya Helen', 'dept': 'BBA', 'year': '3', 'boarding': 'Koduvally'},
            
            # Kondotty Route - 63 students (Large route)
            {'name': 'Parvathy Thiruvothu', 'dept': 'BCA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Qamar Javed', 'dept': 'BCA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Rahman AR', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Shruti Haasan', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Trisha Krishnan', 'dept': 'BBA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Uday Kiran', 'dept': 'BBA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Varun Dhawan', 'dept': 'B.COM', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Warina Hussain', 'dept': 'B.COM', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Ximena Navarrete', 'dept': 'BCA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Yami Gautam', 'dept': 'BCA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Zayed Khan', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Abhishek Bachchan', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Bipasha Basu', 'dept': 'BBA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Celina Jaitly', 'dept': 'BBA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Dino Morea', 'dept': 'B.COM', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Esha Deol', 'dept': 'B.COM', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Fardeen Khan', 'dept': 'BCA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Gul Panag', 'dept': 'BCA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Himesh Reshammiya', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Irrfan Khan', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Jimmy Shergill', 'dept': 'BBA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Kangana Ranaut', 'dept': 'BBA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Lara Dutta', 'dept': 'B.COM', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Mallika Sherawat', 'dept': 'B.COM', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Neil Nitin Mukesh', 'dept': 'BCA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Onir Filmmaker', 'dept': 'BCA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Prachi Desai', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Quentin Tarantino', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Riteish Deshmukh', 'dept': 'BBA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Soha Ali Khan', 'dept': 'BBA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Tusshar Kapoor', 'dept': 'B.COM', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Urvashi Sharma', 'dept': 'B.COM', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Vidya Balan', 'dept': 'BCA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Warwick Davis', 'dept': 'BCA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Xander Berkeley', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Yash Raj Films', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Zeenat Aman', 'dept': 'BBA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Arshad Warsi', 'dept': 'BBA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Boman Irani', 'dept': 'B.COM', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Cyrus Broacha', 'dept': 'B.COM', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Dia Mirza', 'dept': 'BCA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Emraan Hashmi', 'dept': 'BCA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Freida Pinto', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Govinda Ahuja', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Hema Malini', 'dept': 'BBA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Isha Koppikar', 'dept': 'BBA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Jackie Shroff', 'dept': 'B.COM', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Kareena Kapoor', 'dept': 'B.COM', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Lisa Haydon', 'dept': 'BCA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Mahesh Babu', 'dept': 'BCA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Nayanthara South', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Ojas Rajani', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Prabhas Raju', 'dept': 'BBA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Qadri Haider', 'dept': 'BBA', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Rashmika Mandanna', 'dept': 'B.COM', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Samantha Ruth', 'dept': 'B.COM', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Tamannaah Bhatia', 'dept': 'BCA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Upendra Rao', 'dept': 'BCA', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Vijay Thalapathy', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Wajid Khan', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Perinthalmanna'},
            {'name': 'Xavier Samuel', 'dept': 'BBA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Yash KGF', 'dept': 'BBA', 'year': '1', 'boarding': 'Kondotty'},
            {'name': 'Zarina Wahab', 'dept': 'B.COM', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Allu Arjun', 'dept': 'B.COM', 'year': '2', 'boarding': 'Malappuram'},
            {'name': 'Bhavana Menon', 'dept': 'BCA', 'year': '3', 'boarding': 'Perinthalmanna'},
            
            # Edavannapara Route - 18 students (Small route)
            {'name': 'Chiranjeevi Konidela', 'dept': 'BCA', 'year': '1', 'boarding': 'Edavannapara'},
            {'name': 'Deepika Padukone', 'dept': 'BCA', 'year': '1', 'boarding': 'Edavannapara'},
            {'name': 'Eesha Rebba', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mukkam'},
            {'name': 'Fahadh Faasil', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Mukkam'},
            {'name': 'Genelia DSouza', 'dept': 'BBA', 'year': '3', 'boarding': 'Thiruvambady'},
            {'name': 'Hansika Motwani', 'dept': 'BBA', 'year': '3', 'boarding': 'Thiruvambady'},
            {'name': 'Ileana DCruz', 'dept': 'B.COM', 'year': '1', 'boarding': 'Edavannapara'},
            {'name': 'Jyothika Saravanan', 'dept': 'B.COM', 'year': '1', 'boarding': 'Edavannapara'},
            {'name': 'Kajal Aggarwal', 'dept': 'BCA', 'year': '2', 'boarding': 'Mukkam'},
            {'name': 'Lakshmi Manchu', 'dept': 'BCA', 'year': '2', 'boarding': 'Mukkam'},
            {'name': 'Mammootty Muhammed', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Thiruvambady'},
            {'name': 'Nazriya Nazim', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Thiruvambady'},
            {'name': 'Oviya Helen', 'dept': 'BBA', 'year': '1', 'boarding': 'Edavannapara'},
            {'name': 'Parvathy Thiruvothu', 'dept': 'BBA', 'year': '1', 'boarding': 'Edavannapara'},
            {'name': 'Qamar Javed', 'dept': 'B.COM', 'year': '2', 'boarding': 'Mukkam'},
            {'name': 'Rahman AR', 'dept': 'B.COM', 'year': '2', 'boarding': 'Mukkam'},
            {'name': 'Shruti Haasan', 'dept': 'BCA', 'year': '3', 'boarding': 'Thiruvambady'},
            {'name': 'Trisha Krishnan', 'dept': 'BCA', 'year': '3', 'boarding': 'Thiruvambady'},
            
            # Vatakara Route - 34 students
            {'name': 'Uday Kiran', 'dept': 'BCA', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Varun Dhawan', 'dept': 'BCA', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Warina Hussain', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Ximena Navarrete', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Yami Gautam', 'dept': 'BBA', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Zayed Khan', 'dept': 'BBA', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Abhishek Bachchan', 'dept': 'B.COM', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Bipasha Basu', 'dept': 'B.COM', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Celina Jaitly', 'dept': 'BCA', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Dino Morea', 'dept': 'BCA', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Esha Deol', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Fardeen Khan', 'dept': 'BSc CS', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Gul Panag', 'dept': 'BBA', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Himesh Reshammiya', 'dept': 'BBA', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Irrfan Khan', 'dept': 'B.COM', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Jimmy Shergill', 'dept': 'B.COM', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Kangana Ranaut', 'dept': 'BCA', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Lara Dutta', 'dept': 'BCA', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Mallika Sherawat', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Neil Nitin Mukesh', 'dept': 'BSc CS', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Onir Filmmaker', 'dept': 'BBA', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Prachi Desai', 'dept': 'BBA', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Quentin Tarantino', 'dept': 'B.COM', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Riteish Deshmukh', 'dept': 'B.COM', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Soha Ali Khan', 'dept': 'BCA', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Tusshar Kapoor', 'dept': 'BCA', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Urvashi Sharma', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Vidya Balan', 'dept': 'BSc CS', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Warwick Davis', 'dept': 'BBA', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Xander Berkeley', 'dept': 'BBA', 'year': '3', 'boarding': 'Kuttiady'},
            {'name': 'Yash Raj Films', 'dept': 'B.COM', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Zeenat Aman', 'dept': 'B.COM', 'year': '1', 'boarding': 'Vatakara'},
            {'name': 'Arshad Warsi', 'dept': 'BCA', 'year': '2', 'boarding': 'Nadapuram'},
            {'name': 'Boman Irani', 'dept': 'BCA', 'year': '2', 'boarding': 'Nadapuram'}
        ]
        
        # Create students
        for student_data in students_data:
            Student.objects.create(
                name=student_data['name'],
                department=student_data['dept'],
                year=student_data['year'],
                boarding_point=student_data['boarding'],
                excluded=False,
                dismissed=False
            )
        
        # Update bus configuration
        config, _ = BusConfig.objects.get_or_create(id=1)
        config.college_buses = 7
        config.contract_buses = 8
        config.mini_buses = 3
        config.route_distance = 25.0
        config.fuel_efficiency = 8.0
        config.fuel_price = 100.0
        config.save()
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated database with:\n'
                f'- 7 routes with realistic boarding points\n'
                f'- {len(students_data)} students distributed across routes\n'
                f'- Route distribution: Azhinjialm(45), Feroke(38), Calicut(52), 11th Mile(29), Kondotty(63), Edavannapara(18), Vatakara(34)\n'
                f'- Total students: {len(students_data)}'
            )
        )