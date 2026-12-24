from datetime import datetime, timedelta


class Lecture:
    def __init__(self, topic: str, start_time: str, duration: str):
        self.topic = topic
        self.start = datetime.strptime(start_time, "%H:%M")

        dur_dt = datetime.strptime(duration, "%H:%M")
        self.duration = timedelta(hours=dur_dt.hour, minutes=dur_dt.minute)
        self.end = self.start + self.duration


class Conference:
    def __init__(self):
        self.lectures = []

    @staticmethod
    def _format_td(td: timedelta) -> str:
        total_minutes = int(td.total_seconds() // 60)
        hours, minutes = divmod(total_minutes, 60)
        return f"{hours:02d}:{minutes:02d}"

    def add(self, lecture):
        for existing in self.lectures:
            if lecture.start < existing.end and existing.start < lecture.end:
                raise ValueError("Провести выступление в это время невозможно")
        self.lectures.append(lecture)

    def total(self):
        total_td = sum((lec.duration for lec in self.lectures), timedelta())
        return self._format_td(total_td)

    def longest_lecture(self):
        if not self.lectures:
            return "00:00"
        max_td = max(lec.duration for lec in self.lectures)
        return self._format_td(max_td)

    def longest_break(self):
        if len(self.lectures) < 2:
            return "00:00"

        sorted_lectures = sorted(self.lectures, key=lambda lec: lec.start)
        max_break = timedelta()

        for prev_lec, next_lec in zip(sorted_lectures, sorted_lectures[1:]):
            gap = next_lec.start - prev_lec.end
            if gap > max_break:
                max_break = gap

        return self._format_td(max_break)


# INPUT DATA:

# TEST_1:
conference = Conference()

conference.add(Lecture('Простые числа', '08:00', '01:30'))
conference.add(Lecture('Жизнь после ChatGPT', '10:00', '02:00'))
conference.add(Lecture('Муравьиный алгоритм', '13:30', '01:50'))
print(conference.total())
print(conference.longest_lecture())
print(conference.longest_break())

# TEST_2:
conference = Conference()
conference.add(Lecture('Простые числа', '08:00', '01:30'))

try:
    conference.add(Lecture('Жизнь после ChatGPT', '09:00', '02:00'))
except ValueError as error:
    print(error)

# TEST_3:
conference = Conference()
conference.add(Lecture('Простые числа', '08:00', '01:00'))
conference.add(Lecture('Жизнь после ChatGPT', '11:00', '02:00'))

try:
    conference.add(Lecture('Муравьиный алгоритм', '10:00', '04:00'))
except ValueError as error:
    print(error)

# TEST_4:
conference = Conference()
conference.add(Lecture('Муравьиный алгоритм', '09:30', '02:00'))
conference.add(Lecture('Жизнь после ChatGPT', '11:45', '04:00'))
conference.add(Lecture('Простые числа', '08:00', '01:30'))

print(conference.longest_lecture())
print(conference.longest_break())
