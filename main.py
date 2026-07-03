from time import sleep


def counter(start, end, step):
    current = start

    if start < end:
        print(f'COUNTING FROM {start} TO {end} BY {step}:')
        print('=-' * 10)

        while current <= end:
            print(current, end=' ')
            current += step
            sleep(0.5)

        print()
        print('=-' * 10)
        print()

    elif start > end:
        print(f'COUNTING FROM {start} TO {end} BY {step}:')
        print('=-' * 10)

        while current >= end:
            print(current, end=' ')
            current -= step
            sleep(0.5)

        print()
        print('=-' * 10)
        print()


counter(1, 10, 1)
counter(10, 1, 1)

print("NOW IT'S YOUR TURN!")
print('=' * 30)

start = int(input('Start: '))
end = int(input('End: '))
step = int(input('Step: '))

counter(start, end, step)
