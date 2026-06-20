import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # TO DO: get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    while True:
        try:
            city =input('We can help you explore the bikeshare data of either Washington, New York city, or Chicago. Please enter the name of the city you choose: ')
        except:
            print("\nPlease make sure you are typing the name correctly")
            continue
        city= city.lower()
        if city == "newyork city" or city== "new yorkcity" or city == "newyorkcity" or city== 'new york' or city== 'newyork':
            try:
                z= input("Did you mean 'New York city'? ('Yes' or 'No')")
            except:
                print("\nInvalid input, please follow the given instructions")
                continue
            if z.lower() == 'no':
                print("Please stop playing with the program and follow the instructions :)" )
                continue
            elif z.lower() == 'yes':
                city= "new york city"
                break
            else:
                print("Please stop playing with the program and follow the instructions :)" )
                continue 
        elif city == "chicago" or city == "new york city" or city == "washington":
            city = city
            break
        else:
            print("Please make sure you are typing the name correctly")
            continue  
    # TO DO: get user input for month (all, january, february, ... , june)
    while True:
        try:
            month= input('Of only the first 6 months, please enter the name of the month you want to filter the data by (type "all" if you don\'t want to filter by months): ')
        except:
            print("\nPlesae make sure you type the name of the month")
            continue 
                
        month= month.lower()
        months= ['january', 'february', 'march', 'april', 'may', 'june']
        if month == 'all':
            month= month
            break
        elif month in months:
            month= month
            break
        else:
            print("Please make sure you type a name of one of the first 6 months, and that you type it correctly")
            continue                    

    # TO DO: get user input for day of week (all, monday, tuesday, ... sunday)
    while True:
        try:
            day= input('Please enter the name of the day you want to filter the data by (type "all" if you don\'t want to filter by days): ')
        except:
            print("\nPlesae make sure you type the name of the day correctly")
            continue
            
        day= day.lower()
        days= ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
        if day== 'all':
            day= day 
            break
        elif day in days:
            day= day
            break
        else:
            print("Please make sure you type the name of the day correctly")
            continue              

    print('-'*40)
    return city, month, day

def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    df= pd.read_csv(CITY_DATA[city])
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.weekday_name
                   
    if month != 'all': 
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month = months.index(month) +1
        df = df.loc[df['month'] == month]

    if day != 'all':
        df = df.loc[df['day_of_week'] == day.title()]
                   
    return df

def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # TO DO: display the most common month
    if len(set(df['month'])) > 1:
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        df['Start Time'] = pd.to_datetime(df['Start Time'])
        df['month'] = df['Start Time'].dt.month
        most_common_month = df['month'].mode()[0]
        most_common_month= months[most_common_month - 1]
        m = df['month'].value_counts()
        v= list(m[0:])
        k= list(m.index)
        for i in range(len(k)):
            k[i]=months[k[i]-1]
        m= pd.Series(v, k)
        print('The month in which people prefer to use bikeshare is {}.\nHere is a list of the months in order of highest number of people who used bikeshare:\n{}'.format(most_common_month.title(), m))
    else:
        print('It makes no sense to display the most common month in which people used bikeshare when the data is filtered by month! For more meaningful comparisons, please restart the program and type "all" when asked about the month you want to filter the data by')
    
          
          
    # TO DO: display the most common day of week
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['day_of_week'] = df['Start Time'].dt.weekday_name
    if len(set(df['day_of_week'])) > 1:
        most_common_day = df['day_of_week'].mode()[0]
        n= df['day_of_week'].value_counts()
        print('The day on which people prefer to use bikeshare is {}.\nHere is a list of the days (according to the chosen month if one is chosen) in order of highest number of people who used bikeshare:\n{}'.format(most_common_day.title(), n))
    else:
        print('It makes no sense to display the most common day on which people used bikeshare when the data is filtered by day! For more meaningful comparisons, please restart the program and type "all" when asked about the day you want to filter the data by')
        
        
    # TO DO: display the most common start hour
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['hour'] = df['Start Time'].dt.hour
    most_common_hour = df['hour'].mode()[0]
    print('The hour at which people prefer to use bikeshare is {}'.format(most_common_hour))
    
    
    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # TO DO: display most commonly used start station
    most_common_start_station = df['Start Station'].mode()[0]
    print('The most common start station is:\n{}'.format(most_common_start_station))

    # TO DO: display most commonly used end station
    most_common_end_station = df['End Station'].mode()[0]
    print('The most common end station is:\n{}'.format(most_common_end_station))


    # TO DO: display most frequent combination of start station and end station trip
    df['tuple']=list(zip(df['Start Station'], df['End Station']))
    most_common_pairs= df['tuple'].mode()
    print('Here is a list of the most common pairs of start stations and end stations:\n{}'.format(most_common_pairs))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # TO DO: display total travel time
    total_travel_time= df['Trip Duration'].sum()
    print('The total travel time is {} seconds which equals {} minutes, or {} hours, or {} days, or {} years'.format(round(total_travel_time, 1), round(total_travel_time/60, 1), round(total_travel_time/360, 1), round(total_travel_time/8640, 1), round(total_travel_time/(8640*365), 1)))

    # TO DO: display mean travel time
    mean_travel_time= df['Trip Duration'].mean()
    print('The mean travel time is {} seconds'.format(round(mean_travel_time, 1)))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats_1(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # TO DO: Display counts of user types
    user_types = df['User Type'].value_counts()
    print('Here is a count of different user types:\n{}'.format(user_types))
    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)

    # TO DO: Display counts of gender
def user_stats_2(df):
    start_time = time.time()
    genders = df['Gender'].value_counts()
    print('Here is a count of the differnet genders:\n{}'.format(genders))
    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


    # TO DO: Display earliest, most recent, and most common year of birth
def user_stats_3(df):
    start_time = time.time()
    earliest_year = int(df['Birth Year'].min())
    print('This was the year of birth of the oldest person to use bikeshare: {}. They were {} years old in 2017'.format(earliest_year, 2017- earliest_year))
    most_recent_year = int(df['Birth Year'].max())
    print('This was the year of birth of the youngest person to use bikeshare: {}. They were {} years old in 2017'.format(most_recent_year, 2017- most_recent_year))
    most_common_year = df['Birth Year'].mode()
    lst_yrs= list(df['Birth Year'].dropna().astype(int).mode())
    lst_age= [int(2017-year) for year in lst_yrs]
    m= pd.Series(lst_age, lst_yrs)
    print('Here is a list of the most common years of birth of users of bikeshare and their corresponding ages in 2017:\n{}'.format(m))


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)
    

            
                
                
            
                    


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats_1(df)
        if city != 'washington':
            user_stats_2(df)
            user_stats_3(df)
        i=0 
        while True and i >= 0:
            if i > 0:
                try:
                    curiosity= input("Do you want to see more? ('Yes' or 'No')")
                except:
                    print('\nInvalid input, please follow the given instructions')
                    continue
                if curiosity.lower() == 'no':
                    break
                elif curiosity.lower() == 'yes':
                    try:
                        mouth_size= int(input("How many rows do you want to see after the last shown row?"))
                    except:
                        print('\nInvalid input, make sure you type numbers as symbols not words, e.g, "5" not "five"')
                        continue
                    if i + mouth_size > len(pd.read_csv(CITY_DATA[city])):
                        print(pd.read_csv(CITY_DATA[city])[i : ])
                        print("There is no more data to display!")
                        break
                    else:
                        print(pd.read_csv(CITY_DATA[city])[i : i+ mouth_size])
                        i += mouth_size
            else:
                try:
                    y= input("Do you want to see the first 5 rows of raw data? ('Yes' or 'No')")
                except:
                    print('\nInvalid input, please follow the given instructions')
                    continue
                if y.lower() == 'no':
                    break
                else:
                    print(pd.read_csv(CITY_DATA[city])[: 5])
                    i=5 
                

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
