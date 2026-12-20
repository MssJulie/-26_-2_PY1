def find_common_participants(group_1, group_2, separator=','):
    set_1 = set(group_1.split(separator))
    set_2 = set(group_2.split(separator))

    common = set_1.intersection(set_2)
    return sorted(common)


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

common_list = find_common_participants(participants_first_group,participants_second_group, '|')
print(common_list)
