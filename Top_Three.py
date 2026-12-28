def top_three(text):
    count_dict = {}
    
    for x in text.split():
        if x in count_dict:
            count_dict[x] += 1
        else:
            count_dict[x] = 1
            

    sorted_items = sorted(count_dict.items(), key=lambda item: item[1], reverse=True)
    return dict(sorted_items[:3])

paragraph = "Hari is a Good Boy and he studies Good"
print(top_three(paragraph))
