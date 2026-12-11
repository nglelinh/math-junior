---
layout: thtt_article
title: "Ma phương trên máy tính điện tử bỏ túi"
slug: "03-ma-phuong-tren-may-tinh-dien-tu-bo-tui"
section: "Bạn có biết?"
author: "Nguyễn Văn Vĩnh (TP Hồ Chí Minh)"
issue: 214
month: "4"
year: 1995
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/214/03-ma-phuong-tren-may-tinh-dien-tu-bo-tui/
---

Bạn hãy quan sát bàn phím của một máy tính bỏ túi.

Có thể hình dung, các chữ số của bàn phím được sắp xếp trong một hình vuông gồm ba dòng, ba cột, hai đường chéo.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-07-ma-phuong-ban-phim.svg' | relative_url }}" alt="Bàn phím số 3x3 của máy tính điện tử bỏ túi">
  <figcaption>Bàn phím số $3 \times 3$ trên máy tính điện tử bỏ túi</figcaption>
</figure>

Nếu đối với các ma phương của người Trung Hoa và người Ấn Độ, tổng các số trên cùng một dòng, tổng các số trên cùng một cột, tổng các số trên cùng một đường chéo là bằng nhau thì ma phương trên bàn phím của máy tính lại có những tính chất kì lạ sau đây:

### 1) Chia hết cho $3$ trên dòng, cột, đường chéo

Tất cả các số tạo bởi ba chữ số ở trên cùng một dòng, một cột, một đường chéo đều chia hết cho $3$:

| | | | |
| :--- | :--- | :--- | :--- |
| $123 = 3 \cdot 41$ | $456 = 3 \cdot 152$ | $258 = 3 \cdot 86$ | $159 = 3 \cdot 53$ |
| $321 = 3 \cdot 107$ | $654 = 3 \cdot 218$ | $852 = 3 \cdot 284$ | $951 = 3 \cdot 317$ |
| $147 = 3 \cdot 49$ | $789 = 3 \cdot 263$ | $369 = 3 \cdot 123$ | $357 = 3 \cdot 119$ |
| $741 = 3 \cdot 247$ | $987 = 3 \cdot 329$ | $963 = 3 \cdot 321$ | $753 = 3 \cdot 251$ |

Nếu bạn sắp xếp các thương số nhận được trong $16$ phép chia trên đây (số chia là $3$) theo thứ tự từ số nhỏ đến số lớn, rồi lấy hiệu của tất cả các cặp hai số đứng kề nhau thì các kết quả cách đều hai số đầu và cuối là giống nhau:

- **Dãy $16$ thương số:** $41,\; 49,\; 53,\; 86,\; 107,\; 119,\; 123,\; 152,\; 218,\; 247,\; 251,\; 263,\; 284,\; 317,\; 321,\; 329$.
- **Dãy hiệu liên tiếp:** $8,\; 4,\; 33,\; 21,\; 12,\; 4,\; 29,\; 66,\; 29,\; 4,\; 12,\; 21,\; 33,\; 4,\; 8$.

### 2) Chia hết cho $3$ ở các tam giác đặc biệt

Tất cả các số tạo bởi ba chữ số viết ở các đỉnh của tam giác: một đỉnh là một trong bốn đỉnh hình vuông, hai đỉnh còn lại là trung điểm các cạnh hình vuông đều chia hết cho $3$:

| | | | |
| :--- | :--- | :--- | :--- |
| $168 = 3 \cdot 56$ | $348 = 3 \cdot 116$ | $726 = 3 \cdot 242$ | $924 = 3 \cdot 308$ |
| $186 = 3 \cdot 62$ | $384 = 3 \cdot 128$ | $762 = 3 \cdot 254$ | $942 = 3 \cdot 314$ |

Và với $8$ thương số sắp xếp tăng dần:
- **Dãy $8$ thương số:** $56,\; 62,\; 116,\; 128,\; 242,\; 254,\; 308,\; 314$.
- **Dãy hiệu liên tiếp:** $6,\; 54,\; 12,\; 114,\; 12,\; 54,\; 6$.

Nếu bạn lấy $16$ kết quả ở 1) và $8$ kết quả ở 2) sắp xếp lại theo thứ tự từ số nhỏ đến số lớn và tìm hiệu của tất cả các cặp hai số đứng liền nhau thì các kết quả cách đều hai số đầu và cuối cũng giống nhau.

- **Dãy số trộn lẫn là:**
  $41,\; 49,\; 53,\; 56,\; 62,\; 86,\; 107,\; 116,\; 119,\; 123,\; 128,\; 152,\; 218,\; 242,\; 247,\; 251,\; 254,\; 263,\; 284,\; 308,\; 314,\; 317,\; 321,\; 329$.
- **Dãy hiệu các cặp số là:**
  $8,\; 4,\; 3,\; 6,\; 24,\; 21,\; 9,\; 3,\; 4,\; 5,\; 24,\; 66,\; 24,\; 5,\; 4,\; 3,\; 9,\; 21,\; 24,\; 6,\; 3,\; 4,\; 8$.

### 3) Các phân số mẫu số $11$

Xét các phân số có tử số là các số tạo bởi ba chữ số trên cùng một dòng, một cột, một đường chéo còn mẫu số là $11$, bạn sẽ thấy:

- Dòng 1: $\dfrac{123}{11} = 11,(18)$; $\quad \dfrac{321}{11} = 29,(18)$
- Dòng 2: $\dfrac{456}{11} = 41,(45)$; $\quad \dfrac{654}{11} = 59,(45)$
- Dòng 3: $\dfrac{789}{11} = 71,(72)$; $\quad \dfrac{987}{11} = 89,(72)$
- Cột 1: $\dfrac{147}{11} = 13,(36)$; $\quad \dfrac{741}{11} = 67,(36)$
- Cột 2: $\dfrac{258}{11} = 23,(45)$; $\quad \dfrac{852}{11} = 77,(45)$
- Cột 3: $\dfrac{369}{11} = 33,(54)$; $\quad \dfrac{963}{11} = 87,(54)$
- Đường chéo 1: $\dfrac{159}{11} = 14,(45)$; $\quad \dfrac{951}{11} = 86,(45)$
- Đường chéo 2: $\dfrac{357}{11} = 32,(45)$; $\quad \dfrac{753}{11} = 68,(45)$

Hơn nữa, trong số $16$ phân số trên đây, phân số nào có chữ số hàng chục của tử số mà bằng $5$ thì chu kì tuần hoàn của phân số đều là $45$. Những chu kì còn lại lập thành cấp số cộng: $18,\; 36,\; 54,\; 72$.

### 4) Mười ma phương $2 \times 2$ chia hết cho $11$

Nếu từ ma phương ba dòng, ba cột trên đây, bạn tách ra tất cả $10$ ma phương hai dòng, hai cột như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-08-ma-phuong-2x2.svg' | relative_url }}" alt="Mười ma phương 2x2 tách từ bàn phím máy tính">
  <figcaption>Mười ma phương hai dòng, hai cột tách từ bàn phím</figcaption>
</figure>

Mỗi một trong $10$ ma phương hai dòng, hai cột này lại có tính chất đáng chú ý. Chẳng hạn xét ma phương thứ nhất.

Nếu viết tất cả các số tạo thành bởi $4$ chữ số theo chiều thuận hoặc chiều ngược kim đồng hồ bạn sẽ thấy chúng có các tính chất đều là bội số của $11$:

| | | | |
| :--- | :--- | :--- | :--- |
| $1397 = 11 \cdot 127$ | $3179 = 11 \cdot 289$ | $7139 = 11 \cdot 649$ | $9317 = 11 \cdot 847$ |
| $1793 = 11 \cdot 163$ | $3971 = 11 \cdot 361$ | $7931 = 11 \cdot 721$ | $9713 = 11 \cdot 883$ |

Bạn sắp xếp $8$ thương số nhận được theo thứ tự từ nhỏ tới lớn và lấy hiệu của tất cả các cặp hai số đứng liền nhau:
- **Dãy $8$ thương số:** $127,\; 163,\; 289,\; 361,\; 649,\; 721,\; 847,\; 883$.
- **Dãy hiệu liên tiếp:** $36,\; 126,\; 72,\; 288,\; 72,\; 126,\; 36$.

Bây giờ từ tám số: $1397, 1793, 3179, 3971, 7139, 7931, 9317, 9713$ bạn lấy ra hai số bất kì và viết chúng liền nhau (bên trái hoặc bên phải) cũng nhận được một số gồm $8$ chữ số chia hết cho $11$. Chẳng hạn lấy tùy ý ra hai số $1397$ và $3971$, khi đó bạn sẽ có:
$$13973971 = 11 \times 1270361; \qquad 39711397 = 11 \times 3610127.$$

Các số trong $9$ ma phương còn lại cũng có các tính chất tương tự.

### 5) Tổng các tích chéo

Bạn hãy xét tổng của các tích:
$$1 \cdot 5 \cdot 9 + 3 \cdot 4 \cdot 8 + 7 \cdot 2 \cdot 6 = 225,$$
$$3 \cdot 5 \cdot 7 + 1 \cdot 6 \cdot 8 + 9 \cdot 2 \cdot 4 = 225.$$

Như vậy:
$$1 \cdot 5 \cdot 9 + 3 \cdot 4 \cdot 8 + 7 \cdot 2 \cdot 6 = 3 \cdot 5 \cdot 7 + 1 \cdot 6 \cdot 8 + 9 \cdot 2 \cdot 4.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-09-ma-phuong-tich-cheo.svg' | relative_url }}" alt="Sơ đồ tích chéo trên bảng 3x3">
  <figcaption>Tổng các tích theo đường chéo trên bảng $3 \times 3$</figcaption>
</figure>

Bạn thử phát hiện tiếp các tính chất kì lạ của ma phương đã cho. Bạn sẽ hiểu được phần nào điều nhận xét sau đây của nhà toán học nổi tiếng L. Euler: *«Những tính chất của các số mà ngày nay con người biết được, đã được khám phá bằng sự quan sát. Rất nhiều tính chất bình thường nhưng còn chưa chứng minh được, và chỉ có sự quan sát mới giúp con người thấu hiểu các tính chất đó. Bằng quan sát, con người có thể nuôi dưỡng những niềm hi vọng lớn lao, thấu hiểu các sự kiện, đi tới những khám phá mới mẻ».*
