---
layout: thtt_article
title: "Một số bài toán về đại số tổ hợp"
slug: "05-mot-so-bai-toan-ve-dai-so-to-hop"
section: "Chuẩn bị thi vào đại học"
author: "Đặng Thanh Hải – Nguyễn Thị Anh Thơ (GV Học viện PK – KQ Sơn Tây, Hà Nội)"
issue: 419
month: "05"
year: 2012
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/419/05-mot-so-bai-toan-ve-dai-so-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Các bài toán về đại số tổ hợp rất đa dạng và phong phú, thường có mặt trong các kì thi tuyển sinh vào Đại học, Cao đẳng và cả trong các kì thi học sinh giỏi các cấp. Nội dung bài viết này xin đề cập tới một số cách lập nhóm dựa trên hai quy tắc đếm cơ bản là quy tắc cộng và quy tắc nhân. Các bài toán này thường được chia thành ba dạng cơ bản sau đây.*

---

## DẠNG 1. Các phần tử tham gia trong nhóm không lặp lại

**Bài toán 1.** *Từ các chữ số $0, 1, 2, 3, 4, 5$ có thể lập được bao nhiêu số chẵn gồm 5 chữ số đôi một khác nhau?*

**Lời giải.**

- Nếu chữ số hàng vạn lẻ, thì có ba cách chọn từ các chữ số $1, 3, 5$. Do chữ số hàng đơn vị là chẵn, nên có ba cách chọn từ các chữ số $0, 2, 4$. Khi đó các chữ số hàng chục, hàng trăm, hàng nghìn được chọn 3 từ 4 chữ số còn lại. Cách chọn thỏa mãn định nghĩa chỉnh hợp và có $A_4^3$ cách. Theo *quy tắc nhân*, ta có

$$3 \cdot 3 \cdot A_4^3 = 216 \text{ (số)}.$$

- Nếu chữ số hàng vạn chẵn, thì có hai cách chọn từ các chữ số $2, 4$. Từ đó suy ra chữ số hàng đơn vị được chọn từ hai chữ số chẵn còn lại. Khi đó các chữ số hàng chục, hàng trăm, hàng nghìn được chọn 3 từ 4 chữ số còn lại, cách chọn thỏa mãn định nghĩa chỉnh hợp và có $A_4^3$ cách. Theo *quy tắc nhân*, ta có

$$2 \cdot 2 \cdot A_4^3 = 96 \text{ (số)}.$$

Theo *quy tắc cộng*, ta có tất cả $216 + 96 = 312$ (số). $\blacksquare$

---

**Bài toán 2.** *Với các chữ số $1, 2, 3, 4, 5, 6, 7, 8, 9$ có thể lập được bao nhiêu số chẵn có 3 chữ số đôi một khác nhau và không lớn hơn $789$?*

**Lời giải.** Do số có 3 chữ số là số chẵn, nên chữ số hàng đơn vị có 4 cách chọn từ các chữ số $2, 4, 6, 8$.

Do các số được lập không lớn hơn 789, nên chữ số hàng trăm không thể là 8 và 9. Ứng với một cách chọn chữ số hàng đơn vị:

- Nếu chữ số hàng trăm khác 7, thì có 5 cách chọn chữ số hàng trăm (do chữ số hàng trăm nhỏ hơn 7 và khác chữ số hàng đơn vị) và tương ứng có 7 cách chọn chữ số hàng chục. Theo *quy tắc nhân*, ta có $7 \cdot 5 = 35$ (số).
- Nếu chữ số hàng trăm là 7, thì có 6 cách chọn chữ số hàng chục (do chữ số hàng chục nhỏ hơn 9). Theo *quy tắc nhân*, ta có $1 \cdot 6 = 6$ (số).

Theo *quy tắc cộng*, suy ra ứng với mỗi cách chọn chữ số hàng đơn vị có $35 + 6 = 41$ (số).

Vậy theo *quy tắc nhân* có tất cả $4 \cdot 41 = 164$ (số). $\blacksquare$

---

## DẠNG 2. Các phần tử tham gia trong nhóm không lặp lại, song yêu cầu sự có mặt của một số phần tử theo một tính chất nào đó

**Bài toán 3.** *Với các chữ số $0, 1, 2, 3, 4, 5, 6$ có thể lập được bao nhiêu số tự nhiên có 5 chữ số đôi một khác nhau và trong đó nhất thiết phải có mặt chữ số 5?*

**Lời giải.**

- **Cách 1.**
  - Nếu chữ số hàng vạn là 5, thì 4 chữ số còn lại được chọn từ 6 chữ số $0, 1, 2, 3, 4, 6$. Cách chọn thỏa mãn định nghĩa chỉnh hợp và có $A_6^4 = 360$ (cách). Từ đó suy ra có 360 (số).
  - Nếu chữ số hàng vạn khác 5, thì có 5 cách chọn chữ số hàng vạn (do chữ số hàng vạn khác 0). Do chữ số 5 có thể đứng ở 1 trong 4 vị trí hàng nghìn, hàng trăm, hàng chục, hàng đơn vị và ứng với mỗi vị trí đó có $A_5^3$ cách chọn 3 chữ số còn lại, nên theo nguyên lí nhân có $5 \cdot 4 \cdot A_5^3 = 1200$ (số).

  Vậy theo *quy tắc cộng* có $360 + 1200 = 1560$ (số).

- **Cách 2.** Chữ số 5 có thể đứng ở 5 vị trí hàng vạn, hàng nghìn, hàng trăm, hàng chục, hàng đơn vị và ứng với mỗi vị trí này có $A_6^4$ cách chọn 4 vị trí còn lại. Theo *quy tắc nhân*, suy ra có $5 \cdot A_6^4 = 1800$ (số). Trong các số này, ta phải loại bỏ các số mà chữ số 0 đứng ở vị trí hàng vạn. Lập luận tương tự, có $4 \cdot A_5^3 = 240$ (số) như vậy. Từ đó suy ra số các số thỏa mãn điều kiện bài toán là $1800 - 240 = 1560$ (số). $\blacksquare$

---

**Bài toán 4.** *Với các chữ số $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$ có thể lập được bao nhiêu số có 6 chữ số đôi một khác nhau, trong đó hai chữ số 1 và 9 đứng kề nhau?*

**Lời giải.** Từ 10 chữ số đã cho, lập được $C_8^4$ bộ gồm 6 chữ số khác nhau, trong đó luôn có mặt chữ số 1 và 9. Để chữ số 1 và 9 luôn đứng kề nhau thì mỗi bộ gồm 6 chữ số khác nhau ở trên lập được $5! \cdot 2!$ (số). Theo *quy tắc nhân*, suy ra lập được $C_8^4 \cdot 5! \cdot 2!$ (số).

Trong các số được lập, ta phải loại các số có chữ số 0 đứng đầu (hàng chục vạn). Lập luận tương tự có $C_7^3 \cdot 4! \cdot 2!$ (số) như vậy.

Từ đó suy ra số các số thỏa mãn điều kiện bài toán là

$$C_8^4 \cdot 5! \cdot 2! - C_7^3 \cdot 4! \cdot 2! = 15120 \text{ (số)}. \quad \blacksquare$$

---

## DẠNG 3. Các phần tử tham gia trong nhóm có lặp lại

**Bài toán 5.** *Có bao nhiêu số tự nhiên gồm 7 chữ số, biết rằng chữ số 2 có mặt đúng hai lần, chữ số 3 có mặt đúng ba lần và các chữ số còn lại có mặt không quá một lần?*

**Lời giải.** Xét tất cả các số gồm 7 chữ số (kể cả chữ số đầu tiên là 0).

Do chữ số 2 có mặt hai lần, chữ số 3 có mặt ba lần, nên phải chọn 2 chữ số từ 8 chữ số còn lại (do các chữ số còn lại có mặt không quá một lần). Có $C_8^2$ cách chọn 2 chữ số này.

Ứng với mỗi bộ gồm 2 chữ số được chọn cùng với hai chữ số 2, ba chữ số 3 lập được $\dfrac{7!}{3!2!}$ (số) (do hoán vị các chữ số 2 cho nhau và vị trí các chữ số 3 cho nhau thì số các số lập được không đổi). Theo *quy tắc nhân*, ta có

$$C_8^2 \cdot \frac{7!}{3!2!} = 11760 \text{ (số)}.$$

Trong tất cả các số đã lập ở trên, ta phải loại bỏ các số có chữ số 0 đứng ở vị trí đầu. Lập luận tương tự như trên, ta phải loại bỏ

$$C_7^1 \cdot \frac{6!}{3!2!} = 420 \text{ (số)}.$$

Từ đó suy ra số các số thỏa mãn điều kiện bài toán là $11760 - 420 = 11340$ (số). $\blacksquare$

---

**Bài toán 6.** *Cho các chữ số $0, 1, 2, 3, 4$. Hỏi có thể lập được bao nhiêu số có 7 chữ số từ những chữ số trên, trong đó chữ số 4 có mặt đúng ba lần, còn các chữ số khác có mặt đúng một lần?*

**Lời giải.** Xét tất cả các số được lập (kể cả các số có chữ số 0 đứng ở vị trí đầu). Do chữ số 4 có mặt đúng ba lần, các chữ số còn lại có mặt đúng một lần, nên lập được $\dfrac{7!}{3!}$ (số). Trong các số được lập, ta phải loại bỏ các số có chữ số 0 đứng đầu. Lập luận tương tự, ta có $\dfrac{6!}{3!}$ (số) như vậy.

Từ đó suy ra, số các số thỏa mãn điều kiện bài toán là

$$\frac{7!}{3!} - \frac{6!}{3!} = 720 \text{ (số)}.$$

**Nhận xét.** Từ bài toán 5 và bài toán 6, ta rút ra quy tắc tổng quát sau (số các hoán vị lặp): Cho tập $A = \{a_1, a_2, \dots, a_n\}$. Xét tất cả các hoán vị của tập $B$ gồm $m$ phần tử được lấy từ tập $A$, sao cho phần tử $a_i$ có mặt trong tập $B$ đúng $k_i$ lần ($i = 1, 2, \dots, n$), với điều kiện $k_1 + k_2 + \dots + k_n = m$. Khi đó số các hoán vị là

$$\frac{m!}{k_1! k_2! \dots k_n!}$$

(kết quả này chứng minh khá đơn giản, xin dành cho bạn đọc).

---

### BÀI TẬP TỰ LUYỆN

1. Cho các chữ số $0, 1, 2, 3, 4, 5$. Hỏi có thể lập được bao nhiêu số có 9 chữ số từ những chữ số trên, trong đó chữ số 5 có mặt đúng hai lần, chữ số 0 có mặt đúng ba lần, còn các chữ số khác có mặt đúng một lần?
2. Từ các chữ số $1, 2, 3, 4, 5, 6, 7$ có thể lập được bao nhiêu số gồm 5 chữ số đôi một khác nhau, trong đó phải có mặt các chữ số $1, 2, 3$ đứng kề nhau?
