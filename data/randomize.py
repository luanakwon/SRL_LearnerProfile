import pandas as pd
import numpy as np


# create 0 dataframe with column 'course_start_at, n_rows = 4000
df = pd.DataFrame(columns=['course_start_at'], index=range(4000))

# randomize dataframe and make it toy example

# randomize course_start_at
# random pick from 2026-01-01 or 2026-09-01
df['course_start_at'] = df['course_start_at'].apply(lambda x: '2026-01-01' if np.random.rand() < 0.5 else '2026-09-01')

# randomize section_id to 10 sections
df['section_id'] = np.random.randint(1, 11, size=len(df))

# randomize user_id to 200 users
df['user_id'] = np.random.randint(1, 201, size=len(df))

# randomize asgnment_id as section_id*100 + random from 1 to 10
df['assignment_id'] = df['section_id']*100 + np.random.randint(1, 21, size=len(df))

# randomize assignment_unlock_at from course_start_at to course_start_at + 80 days
df['assignment_unlock_at'] = df.apply(lambda row: pd.to_datetime(row['course_start_at']) + pd.Timedelta(days=np.random.randint(0, 81)), axis=1)

# randomize assignment_due_at from assignment_unlock_at to assignment_unlock_at + 31 days
df['assignment_due_at'] = df.apply(lambda row: row['assignment_unlock_at'] + pd.Timedelta(days=np.random.randint(1, 32)), axis=1)

# randomize submitted_at from assignment_unlock_at to assignment_due_at + 10 days
df['submitted_at'] = df.apply(lambda row: row['assignment_unlock_at'] + pd.Timedelta(days=np.random.randint(0, (row['assignment_due_at'] - row['assignment_unlock_at']).days + 11)), axis=1)

# drop duplicate by (user_id, assignment_id) and keep the first one
df = df.drop_duplicates(subset=['user_id', 'assignment_id'], keep='first')
print(f"created {len(df)} unique submissions")

df.to_csv("data/submissions.csv", index=False)



# load randomized submissions
submissions = pd.read_csv(".\\data\\submissions.csv", usecols=['user_id', 'section_id'])

outcomes = submissions.copy().drop_duplicates().reset_index(drop=True)

# add column: course_id = section_id // 2
outcomes['course_id'] = outcomes['section_id'] // 2

# add column: total_activity_time = random from 0 to 10000
outcomes['total_activity_time'] = np.random.randint(0, 10001, size=len(outcomes))

# add column: final_score = random from 0 to 100
outcomes['final_score'] = np.random.randint(0, 101, size=len(outcomes))

# add column: page_views = random from 0 to 1000
outcomes['page_views'] = np.random.randint(0, 1001, size=len(outcomes))   

# add column: participations = random from 0 to 100
outcomes['participations'] = np.random.randint(0, 101, size=len(outcomes))        

outcomes.to_csv(".\\data\\outcomes.csv", index=False)

print(f"created {len(outcomes)} unique outcomes")