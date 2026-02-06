import itertools
import random
import json

balls = ['红', '黄', '蓝', '绿']

rules = {
  "红红":"黄",
  "红黄":"蓝",
  "红蓝":"绿",
  "红绿":"蓝",
  "黄蓝":"红",
  "黄绿":"红",
  "黄红":"绿",
  "黄黄":"蓝",
  "蓝蓝":"黄",
  "蓝绿":"红",
  "蓝红":"黄",
  "蓝黄":"绿",
  "绿蓝":"红",
  "绿绿":"黄",
  "绿红":"蓝",
  "绿黄":"绿",
}

def get_ans_cot(color_squence):
    process_ans = []
    temp = color_squence[0]
    for i in range(1,len(color_squence)):
        temp = temp + color_squence[i]
        process = temp + "=" + rules[temp]
        process_ans.append(process)
        temp = rules[temp]
    return temp,process_ans
def get_ans_direct(color_squence):
    process_ans = []
    temp = color_squence[0]
    # abcd
    for i in range(1,len(color_squence)):
        temp = temp + color_squence[i]
        temp_ans = rules[temp]
        temp = temp_ans
    return temp
def read_file(filepath):
    data = []
    with open(filepath,'r',encoding='utf-8')as f:
        for line in f:
            temp = line.split('\t')[0].replace("=","")
            data.append(temp)
    return data
def get_colorsquence(balls,balls_num):
    permutations = list(itertools.product(balls, repeat=balls_num))
    random.shuffle(permutations)
    random.shuffle(permutations)
    random.shuffle(permutations)
    return permutations
def write_res(file_path,data):
    with open(file_path, 'w', encoding='utf-8') as file:
        for d in data:
            file.write(d)
    
def get_cot(input_data,process_ans):
    prompt = input_data + '='
    current_string = input_data
    output_data = ""
    step = 1
    for rule in process_ans:
        left, right = rule.split('=')
        if left in current_string:
            temp  = current_string
            current_string = current_string.replace(left, right, 1)  # 只替换第一次出现的
            # 拼接输出字符串
            output_data += f"第{step}步解析：\n根据规则:{rule}\n因此，颜色序列{temp}可以替换为{current_string}\n"
            step += 1
    output_data += f"因此，该颜色序列的最终结果为{current_string}。"
    json_data = {
        "instruction": prompt,
        "input":"",
        "output":output_data
    }
    return json_data
# 
def gen_DSFT_data(balls_num, train_path, test_path, train_data_rate=0.7):
    results = []
    color_list = get_colorsquence(balls,balls_num)
    random.shuffle(color_list)
    for perm in color_list:
        color_string = ''.join(perm)
        ans = get_ans_direct(color_string)
        line = color_string + "=\t" + ans +'\n'
        results.append(line)
    write_res(train_path,results[:int(len(color_list) * train_data_rate)])
    write_res(test_path,results[int(len(color_list) * train_data_rate):])


def gen_sft_data(input_file, json_file):
    data = []
    with open(input_file,'r',encoding='utf-8')as f:
        for line in f:
            temp = line.strip().split('\t')
            data.append(temp)
    result = []
    for d in data:
        json_data = {
            "instruction": d[0],
            "input":"",
            "output":d[1]
        }
        result.append(json_data)
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

def gen_cot_data(input_file, json_file):
    data = []
    with open(input_file,'r',encoding='utf-8')as f:
        for line in f:
            temp = line.strip().split('\t')[0][:-1]
            data.append(temp)
    result = []
    for d in data:
        a, b = get_ans_cot(d)
        result.append(get_cot(d, b))
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

        

if __name__ == '__main__':
    #gen sequence
    gen_DSFT_data(balls_num=5, train_path='./color_5_train.txt', test_path='./color_5_test.txt')
    # gen sft data
    gen_sft_data(input_file="./color_5_train.txt", json_file="./color_5_train.json")
    # get cot data
    gen_cot_data(input_file="./color_5_train.txt", json_file="./color_5_cot_train.json")