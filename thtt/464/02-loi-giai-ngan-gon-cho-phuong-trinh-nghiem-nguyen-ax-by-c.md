---
layout: thtt_article
title: "Lời giải ngắn gọn cho phương trình nghiệm nguyên ax + by = c"
slug: 02-loi-giai-ngan-gon-cho-phuong-trinh-nghiem-nguyen-ax-by-c
section: "Dành cho Trung học cơ sở"
author: "Trần Xuân Uy (Nam Định)"
issue: 464
month: "02"
year: 2016
magazine_pages: "4–5, tiếp tr. 14–15"
pages: [6, 7, 16, 17]
lang: vi
permalink: /thtt/464/02-loi-giai-ngan-gon-cho-phuong-trinh-nghiem-nguyen-ax-by-c/
---

Phương trình nghiệm nguyên $ax + by = c$ $(*)$ với $a, b, c$ là các số nguyên cho trước là một dạng PT khá đơn giản. Với $d = (a, b)$, khi đó $(*)$ vô nghiệm nếu $c$ không chia hết cho $d$ và $(*)$ có vô số nghiệm nếu $c$ chia hết chia $d$.

Ở trường hợp thứ hai, không mất tổng quát giả sử $d = 1$ (nếu $d \ne 1$ thì ta chia cả hai vế cho $d$). Khi đó nếu $(x_0; y_0)$ là một nghiệm của $(*)$ thì ta có $ax_0 + by_0 = c$, suy ra

$$(*) \Leftrightarrow x = \frac{-by + c}{a} = \frac{-by + ax_0 + by_0}{a} = x_0 - b \cdot \frac{y - y_0}{a}.$$

Đặt $\dfrac{y - y_0}{a} = t \in \mathbb{Z}$, ta có $x = x_0 - bt;\; y = at + y_0$.

Vậy $(*)$ có vô số nghiệm nguyên:

$$\begin{cases} x = x_0 - bt \\ y = y_0 + at \end{cases} \quad \text{với } t \in \mathbb{Z}.$$

Sau đây ta xét PT nghiệm nguyên $(*)$ với $a, b, c \in \mathbb{Z},\; a \ne 0,\; b \ne 0,\; (a, b, c) = 1,\; (a, b) = 1$.

## 1. Trường hợp nhẩm được nghiệm

Lời giải sẽ ngắn gọn hơn khi áp dụng kết quả trên (chỉ cần đặt ẩn phụ một lần do trong biểu thức $t = \dfrac{y - y_0}{a}$ hệ số của $y$ bằng $1$).

### Ví dụ 1
Tìm nghiệm nguyên của phương trình $12x - 7y = 45$ $(1)$.

**Phân tích.** Do $x, y$ phải tìm là các số nguyên nên $7y \vdots 3$ mà $(7, 3) = 1 \Rightarrow y \vdots 3$.

**Lời giải.**
- Chọn $y = -3$ ta nhẩm được $x = 2$ nên $(1)$ có một nghiệm nguyên $(x_0; y_0) = (2; -3)$.

*Cách 1:* Từ $(1)$ ta rút ra được:

$$x = \frac{7y + 45}{12} = \frac{7y + 12 \cdot 2 - 7 \cdot (-3)}{12} = 2 + 7 \cdot \frac{y + 3}{12}.$$

Đặt $\dfrac{y + 3}{12} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = 2 + 7t$ và $y = 12t - 3$. Vậy $(1)$ có vô số nghiệm nguyên: $\begin{cases} x = 2 + 7t \\ y = -3 + 12t \end{cases}$ với $t \in \mathbb{Z}$.

- Chọn $y = 9$ ta nhẩm được $x = 9$ nên $(1)$ có một nghiệm nguyên $(x_0; y_0) = (9; 9)$.

*Cách 2 (rút $x$ theo $y$):* Từ $(1)$ ta rút ra được:

$$x = \frac{7y + 45}{12} = \frac{7y + 12 \cdot 9 - 7 \cdot 9}{12} = 9 + 7 \cdot \frac{y - 9}{12}.$$

Đặt $\dfrac{y - 9}{12} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = 9 + 7t$ và $y = 12t + 9$. Vậy, $(1)$ có vô số nghiệm nguyên: $\begin{cases} x = 9 + 7t \\ y = 9 + 12t \end{cases}$ với $t \in \mathbb{Z}$.

*Cách 3 (rút $y$ theo $x$):* Từ $(1)$ ta rút ra được:

$$y = \frac{12x - 45}{7} = \frac{12x - 12 \cdot 9 + 7 \cdot 9}{7} = 9 + 12 \cdot \frac{x - 9}{7}.$$

Đặt $\dfrac{x - 9}{7} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $y = 9 + 12t$ và $x = 7t + 9$. Vậy $(1)$ có vô số nghiệm nguyên: $\begin{cases} x = 9 + 7t \\ y = 9 + 12t \end{cases}$ với $t \in \mathbb{Z}$.

*Nhận xét:*
- Nếu $(*)$ có $(a, c) \ne 1$ hoặc $(b, c) \ne 1$ thì ta sử dụng tính chất chia hết để nhẩm nghiệm sẽ dễ dàng hơn.
- Các công thức nghiệm trên là tương đương.
- Tính $x$ theo $y$ hoặc tính $y$ theo $x$ đều cho lời giải ngắn gọn mà không cần so sánh $|a|$ với $|b|$ để lựa chọn.

---

### Ví dụ 2
Tìm nghiệm nguyên của phương trình $11x + 18y = 120$ $(2)$.

**Phân tích.** Do $x, y$ phải tìm là các số nguyên nên $11x \vdots 6$ mà $(11, 6) = 1 \Rightarrow x \vdots 6$.

Chọn $x = 6$ ta nhẩm được $y = 3$ nên $(2)$ có một nghiệm nguyên $(x_0; y_0) = (6; 3)$.

**Lời giải.** Từ $(2)$ ta rút ra được $x$ bằng:

$$\frac{-18y + 120}{11} = \frac{-18y + 11 \cdot 6 + 18 \cdot 3}{11} = 6 - 18 \cdot \frac{y - 3}{11}.$$

Đặt $\dfrac{y - 3}{11} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = 6 - 18t$ và $y = 11t + 3$. Vậy $(2)$ có vô số nghiệm nguyên: $\begin{cases} x = 6 - 18t \\ y = 3 + 11t \end{cases}$ với $t \in \mathbb{Z}$.

---

### Ví dụ 3
Tìm nghiệm nguyên dương của phương trình $11x + 8y = 73$ $(3)$.

**Phân tích.** Do $(11, 73) = 1,\; (8, 73) = 1$, ta không sử dụng được tính chất chia hết. Ở đây ta có thể nhẩm được một nghiệm của phương trình bằng một vài phép thử đơn giản, chẳng hạn: chọn $y = 5$ ta được $x = 3$ để cho $11 \cdot 3 + 8 \cdot 5 = 73$.

**Lời giải.** Từ $(3)$ ta rút ra được:

$$x = \frac{-8y + 73}{11} = \frac{-8y + 11 \cdot 3 + 8 \cdot 5}{11} = 3 - 8 \cdot \frac{y - 5}{11}.$$

Đặt $\dfrac{y - 5}{11} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = 3 - 8t$ và $y = 11t + 5$.

Do $x = 3 - 8t > 0$ và $y = 11t + 5 > 0$ suy ra $-\dfrac{5}{11} < t < \dfrac{3}{8} \Rightarrow t = 0$. Vậy $(3)$ có nghiệm nguyên dương duy nhất là: $(x; y) = (3; 5)$.

*Nhận xét.* Khi việc nhẩm nghiệm trực tiếp gặp khó khăn (giá trị lớn, ...), ta có thể rút ẩn này theo ẩn kia, tách lấy phần nguyên. Chẳng hạn, rút $y = \dfrac{73 - 11x}{8} = 9 - x + \dfrac{1 - 3x}{8}$, do $\dfrac{1 - 3x}{8} \in \mathbb{Z}$ dễ dàng chọn được $x = -5$, tương ứng có $y = 16$.

---

### Ví dụ 4
Viết $47$ thành tổng hai số nguyên dương, một số chia hết cho $4$, một số chia hết cho $11$.

**Phân tích.** Các số nguyên dương chia hết cho $4$ và $11$ lần lượt có dạng $4x$ và $11y$ ($x, y$ nguyên dương), thỏa mãn điều kiện: $4x + 11y = 47$. Chọn $y = 5$ ta nhẩm được $x = -2$.

**Lời giải.** Gọi hai số nguyên dương cần tìm là $4x$ và $11y$ ($x, y \in \mathbb{Z}^+$), ta có: $4x + 11y = 47$. $(4)$

$$(4) \Leftrightarrow x = \frac{-11y + 4 \cdot (-2) + 11 \cdot 5}{4} = -2 - 11 \cdot \frac{y - 5}{4}.$$

Đặt $\dfrac{y - 5}{4} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = -2 - 11t$ và $y = 4t + 5$.

Do $x = -2 - 11t > 0$ và $y = 4t + 5 > 0$ suy ra $-\dfrac{5}{4} < t < -\dfrac{2}{11} \Rightarrow t = -1 \Rightarrow x = 9;\; y = 1$.

Vậy $47 = 36 + 11$.

---

### Ví dụ 5
Tìm nghiệm nguyên dương nhỏ nhất của phương trình: $16x - 25y = 1$ $(5)$.

**Phân tích.** Ta có $16x$ chẵn $\Rightarrow 25y$ lẻ $\Rightarrow y$ lẻ $\Rightarrow 25y$ có tận cùng là $5 \Rightarrow 16x$ có tận cùng là $6 \Rightarrow x$ có tận cùng là $1$ hoặc $6$. Thử chọn $x = 11$ ta tìm được $y = 7$.

**Lời giải.** Từ $(5)$ ta rút ra được $x$ bằng:

$$\frac{25y + 1}{16} = \frac{25y + 16 \cdot 11 - 25 \cdot 7}{16} = 11 + 25 \cdot \frac{y - 7}{16}.$$

Đặt $\dfrac{y - 7}{16} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = 11 + 25t$ và $y = 16t + 7$.

Do $x = 11 + 25t > 0$ và $y = 16t + 7 > 0$ suy ra $t > -\dfrac{11}{25};\; t > -\dfrac{7}{16} \Rightarrow t \ge 0$.

Các công thức tính $x, y$ theo $t$ có dạng hàm số bậc nhất có các hệ số góc dương nên $x$ và $y$ nhỏ nhất $\Leftrightarrow t$ nhỏ nhất, ta được $t = 0$. Khi đó ta có nghiệm nguyên dương nhỏ nhất của $(5)$ là: $(x; y) = (11; 7)$.

---

### Ví dụ 6
Tìm nghiệm nguyên của phương trình $7x + 4y = 100$ $(6)$.

**Lời giải.** Ta có $(6) \Leftrightarrow x = \dfrac{-4y + 100}{7} = -4 \cdot \dfrac{y - 25}{7}$.

Đặt $\dfrac{y - 25}{7} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$. Suy ra $(6)$ có vô số nghiệm nguyên: $\begin{cases} x = -4t \\ y = 25 + 7t \end{cases}$ với $t \in \mathbb{Z}$.

*Nhận xét:*
- Có thể hỗ trợ việc nhẩm nghiệm bằng cách linh hoạt áp dụng các tính chất như trong *VD5*.
- Trường hợp đặc biệt, nếu $\text{ƯCLN}(a, c) = a$, hoặc $\text{ƯCLN}(b, c) = b$ thì lời giải của $(*)$ còn ngắn gọn hơn (như *VD6*).

---

## 2. Trường hợp không nhẩm được nghiệm

Cũng giống như khi ta không quan tâm đến việc nhẩm nghiệm của PT, khi đó ta sẽ phải rút ẩn này theo ẩn kia, tách lấy phần nguyên và đặt ẩn phụ; lặp lại quá trình này cho đến khi đạt được ẩn phụ $t_{i+1} = \dfrac{mt_i + n}{p}$ trong đó $m = 1$ ($t_i = pt_{i+1} - n$).

### Ví dụ 7
Tìm nghiệm nguyên của phương trình $17x - 39y = 4$ $(7)$.

**Lời giải.**
- *Không nhẩm nghiệm.*

*Cách 1:* Từ $(7)$ ta rút ra được:

$$x = \frac{39y + 4}{17} = 2y + \frac{5y + 4}{17}.$$

Đặt $\dfrac{5y + 4}{17} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Ta có $\dfrac{5y + 4}{17} = t \Leftrightarrow y = \dfrac{17t - 4}{5} = 3t + \dfrac{2t - 4}{5}$.

Đặt $\dfrac{2t - 4}{5} = t_1$, do $y, t \in \mathbb{Z} \Rightarrow t_1 \in \mathbb{Z}$.

Ta có $\dfrac{2t - 4}{5} = t_1 \Leftrightarrow t = \dfrac{5t_1 + 4}{2} = 2t_1 + 2 + \dfrac{t_1}{2}$.

Đặt $\dfrac{t_1}{2} = t_2$, do $t, t_1 \in \mathbb{Z} \Rightarrow t_2 \in \mathbb{Z}$.

Từ đó $t = 5t_2 + 2;\; x = 14 + 39t_2;\; y = 17t_2 + 6$.

Vậy, $(7)$ có vô số nghiệm nguyên: $\begin{cases} x = 14 + 39t_2 \\ y = 6 + 17t_2 \end{cases}$ với $t_2 \in \mathbb{Z}$.

*Nhận xét:*
- Việc không nhẩm được nghiệm hoặc không nhẩm nghiệm dẫn đến lời giải dài dòng, việc biến đổi và tính toán nhiều dễ gây nhầm lẫn.
- Thực chất mỗi lần đặt ẩn phụ là một lần đưa PT về dạng đơn giản hơn. Ví dụ khi đặt $\dfrac{5y + 4}{17} = t$, thực chất là ta tiếp tục giải PT nghiệm nguyên $-5y + 17t = 4$. Vì vậy tiếp tục nhẩm được nghiệm sẽ là phương án tốt nhất.

- *Nhẩm nghiệm khi có cơ hội.* Ở PT trên ta nhẩm được một nghiệm $(y_0; t_0) = (6; 2)$.

*Cách 2:* Từ $(7)$ ta rút ra được:

$$x = \frac{39y + 4}{17} = 2y + \frac{5y + 4}{17} = 2y + \frac{5y - 5 \cdot 6 + 17 \cdot 2}{17} = 2y + 2 + 5 \cdot \frac{y - 6}{17}.$$

Đặt $\dfrac{y - 6}{17} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$. Suy ra $(7)$ có vô số nghiệm nguyên: $\begin{cases} x = 14 + 39t \\ y = 6 + 17t \end{cases}$ với $t \in \mathbb{Z}$.

---

### Ví dụ 8
Tìm nghiệm nguyên dương nhỏ nhất của phương trình $41x - 37y = 187$ $(8)$.

**Lời giải.** Từ $(8)$ ta rút ra được:

$$y = \frac{41x - 187}{37} = x - 5 + \frac{4x - 2}{37} = x - 5 + \frac{4x + 4 \cdot 18 - 37 \cdot 2}{37} = x - 7 + 4 \cdot \frac{x + 18}{37}.$$

Đặt $\dfrac{x + 18}{37} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$.

Từ đó $x = -18 + 37t$ và $y = -25 + 41t$.

Do $x = -18 + 37t > 0;\; y = -25 + 41t > 0$ suy ra $t > \dfrac{18}{37};\; t > \dfrac{25}{41} \Rightarrow t \ge 1 \Rightarrow x$ và $y$ nhỏ nhất $\Leftrightarrow t = 1$. Khi đó $t = 1$. Vậy $(8)$ có nghiệm nguyên dương nhỏ nhất là: $(x; y) = (19; 16)$.

*Nhận xét:* Khi tách được đến $\dfrac{4x - 2}{37}$, ta cần tiếp tục giải PT nghiệm nguyên $-4x + 37t = -2$. Điều này tương đương với việc tách được $-2$ trong biểu thức $\dfrac{4x - 2}{37}$ thành tổng của hai số nguyên, một số chia hết cho $4$, một số chia hết cho $37$ (dễ thấy $-2 = 72 - 74 = 4 \cdot 18 - 37 \cdot 2$).

---

### Ví dụ 9
Tìm nghiệm nguyên của phương trình $40x - 31y = 1$ $(9)$.

**Phân tích.**
- Ta thấy $40x$ có chữ số tận cùng là $0 \Rightarrow 31y$ có chữ số tận cùng là $9$; chọn $y = 9$ ta nhẩm được $x = 7$.
- Nếu tách $y = \dfrac{40x - 1}{31} = x + \dfrac{9x - 1}{31}$, ta có thể tách $-1$ thành tổng của hai số nguyên, một số chia hết cho $9$, một số chia hết cho $31$, ta có: $-1 = 62 - 63 = 31 \cdot 2 - 9 \cdot 7$.

**Lời giải.**

*Cách 1:* Từ $(9)$ ta rút ra được:

$$x = \frac{31y + 1}{40} = \frac{31y + 40 \cdot 7 - 31 \cdot 9}{40} = 7 + 31 \cdot \frac{y - 9}{40}.$$

Đặt $\dfrac{y - 9}{40} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$. Suy ra $(9)$ có vô số nghiệm nguyên: $\begin{cases} x = 7 + 31t \\ y = 9 + 40t \end{cases}$ với $t \in \mathbb{Z}$.

*Cách 2:* Từ $(9)$ ta rút ra được:

$$y = \frac{40x - 1}{31} = x + \frac{9x - 1}{31} = x + \frac{9x + 31 \cdot 2 - 9 \cdot 7}{31} = x + 2 + 9 \cdot \frac{x - 7}{31}.$$

Đặt $\dfrac{x - 7}{31} = t$, do $x, y \in \mathbb{Z} \Rightarrow t \in \mathbb{Z}$. Suy ra $(9)$ có vô số nghiệm nguyên: $\begin{cases} x = 7 + 31t \\ y = 9 + 40t \end{cases}$ với $t \in \mathbb{Z}$.

---

## Bài tập vận dụng

1. Giải các phương trình với nghiệm nguyên:
   - a) $3x + 17y = 159$
   - b) $2x + 13y = 156$
   - c) $5x - 7y = 21$
   - d) $11x - 7y = 31$
   - e) $11x - 20y = 49$
   - f) $9x + 20y = 547$
   - g) $117x + 38y = 2$
2. Viết $112$ thành tổng của hai số nguyên dương, một số chia hết cho $5$, số còn lại chia hết cho $7$.
3. Tìm các số nguyên dương $x, y$ nhỏ nhất nghiệm đúng phương trình:
   - a) $15x - 49y = 11$
   - b) $17x - 29y = 100$
4. Tìm hai số dương nhỏ nhất thỏa mãn: hiệu của chúng là $10$, số bị trừ chia hết cho $8$, số trừ chia hết cho $17$.
5. Tìm số học sinh của một lớp học, biết rằng khi xếp hàng, nếu xếp mỗi hàng $5$ học sinh thì thừa $3$ học sinh, nếu xếp mỗi hàng $7$ học sinh thì thừa $1$ học sinh.
6. Cần đặt một ống nước dài $21\text{ m}$ bằng hai loại ống: ống dài $2\text{ m}$ và ống dài $3\text{ m}$. Hỏi mỗi loại cần mấy ống để không bị bỏ phí một đoạn ống nào?
7. Tìm nghiệm nguyên dương nhỏ nhất của hệ $\begin{cases} x + 2y + 3z = 20 \\ 3x + 5y + 4z = 37. \end{cases}$
8. *(Bài toán cổ).* Mai em đi chợ phiên. Anh gửi một tiền ($60$ đồng). Mua cam cùng quýt. Không nhiều thì ít. Mua lấy $100$. Cam $3$ đồng một. Quýt $1$ đồng năm. Thanh yên tươi tốt. $5$ đồng một trái. Hỏi mua mỗi thứ mấy trái?
9. *(Bài toán cổ).* Một trăm con trâu. Một trăm bó cỏ. Trâu đứng ăn $5$. Trâu nằm ăn $3$. Lụ khụ trâu già. Ba con $1$ bó. Hỏi mỗi loại trâu có mấy con?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/minh-hoa-trau.webp' | relative_url }}" alt="Minh họa bài toán cổ Trăm trâu trăm cỏ">
  <figcaption>Minh họa bài toán cổ «Trăm trâu trăm cỏ»</figcaption>
</figure>
