# from faker import Faker  #Faker нужна, чтобы автоматически придумывать и подставлять реалистичные данные
# fake = Faker('ru_RU')
# employees = []
# for i in range (4):
#     person={
#         'id':i,
#         'name': fake.name(),
#         'position': fake.job(),
#         'city': fake.city()
#     }
#     employees.append(person)
#
# for emp in employees:
#     print(f"{emp['id']}. {emp['name']} — {emp['position']} ({emp['city']}")
#     # two sum
          for i in range(len(nums)):
              for j in range(i + 1, len(nums)):
                  if nums[i] + nums [j] == target:
                      return [i, j]


