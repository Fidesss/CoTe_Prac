<br>

# 🎢 [의상](https://school.programmers.co.kr/learn/courses/30/lessons/42578) **[ Lv 2 ]**
<br>

## 📚 문제
> 코니는 매일 다른 옷을 조합하여 입는것을 좋아합니다.

> 예를 들어 코니가 가진 옷이 아래와 같고, 오늘 코니가 동그란 안경, 긴 코트, 파란색 티셔츠를 입었다면 다음날은 청바지를 추가로 입거나 동그란 안경 대신 검정 선글라스를 착용하거나 해야합니다.

<img width="263" height="178" alt="image" src="https://github.com/user-attachments/assets/28f73306-4200-4872-85e3-272074db9d21" />

> 코니는 각 종류별로 최대 1가지 의상만 착용할 수 있습니다. 예를 들어 위 예시의 경우 동그란 안경과 검정 선글라스를 동시에 착용할 수는 없습니다.

> 착용한 의상의 일부가 겹치더라도, 다른 의상이 겹치지 않거나, 혹은 의상을 추가로 더 착용한 경우에는 서로 다른 방법으로 옷을 착용한 것으로 계산합니다.

> 코니는 하루에 최소 한 개의 의상은 입습니다.

> 코니가 가진 의상들이 담긴 2차원 배열 clothes가 주어질 때 서로 다른 옷의 조합의 수를 return 하도록 solution 함수를 작성해주세요.
<br>

## 🗒️ 제한사항
> clothes의 각 행은 [의상의 이름, 의상의 종류]로 이루어져 있습니다.

> 코니가 가진 의상의 수는 1개 이상 30개 이하입니다.

> 같은 이름을 가진 의상은 존재하지 않습니다.

> clothes의 모든 원소는 문자열로 이루어져 있습니다.

>모든 문자열의 길이는 1 이상 20 이하인 자연수이고 알파벳 소문자 또는 '_' 로만 이루어져 있습니다.
<br>

## ⌨️ 입출력
<img width="335" height="286" alt="image" src="https://github.com/user-attachments/assets/4dd86c33-baa7-4ee6-9579-ef1eb851737c" />
<br>

## 💻 입출력 예 설명

> [!NOTE]
> 예제 #1
> headgear에 해당하는 의상이 yellow_hat, green_turban이고 eyewear에 해당하는 의상이 blue_sunglasses이므로 아래와 같이 5개의 조합이 가능합니다.
```text
1. yellow_hat
2. blue_sunglasses
3. green_turban
4. yellow_hat + blue_sunglasses
5. green_turban + blue_sunglasses
```

> [!NOTE]
> 예제 #2
```text
1. crow_mask
2. blue_sunglasses
3. smoky_makeup
```
> face에 해당하는 의상이 crow_mask, blue_sunglasses, smoky_makeup이므로 아래와 같이 3개의 조합이 가능합니다.
<br>

<details>

  <summary> 
  
  ## 🎈 문제 풀이
  </summary>
  
## 🙈 처음 문제에 대한 생각과 문제
> 의상을 선택할 때 리스트에서 headhear, eyewear 이런식으로 키워드를 뽑아서 딕셔너리 형태로 개수를 샌다.
> 총 옷을 입거나 안 입거나의 가짓수는 안입는 경우의 수 포함하여 ex) head가 3개, eye가 3개 라고할때
> * (3 + 1) * (3 + 1) - 1 = 15이다.
> 이런식으로 접근하여 중복된 키워드는 모두 딕셔너리에 숫자를 세는 것 처럼 접근

</br>

## 📄 중요 로직
```python
dict_clothes[key] = dict_clothes.get(key, 0) + 1
```

</br>

<!-- ## 📜 전체 로직
> 1.  -->

</br>

<!-- ## 🪄 참고 자료
> ### 코딩테스트 합격자 되기 파이썬 편 -->

</details>
