temperature=15
if temperature>=30:
    print('its a hot day and stay hydrated')
elif 20<= temperature <= 29:
    print('its a warm day and Enjoy the weather')
elif 10<= temperature <= 19:
    print('its a cool day and wear a jacket')
else:
    print('its a cold day and stay warm')
for x in range(1,21):
    if x %3==0:
        print(x)
