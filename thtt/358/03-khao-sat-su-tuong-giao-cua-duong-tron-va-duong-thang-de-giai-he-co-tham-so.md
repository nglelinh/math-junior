---
layout: thtt_article
title: "Khảo sát sự tương giao của đường tròn và đường thẳng để giải hệ có tham số"
slug: "03-khao-sat-su-tuong-giao-cua-duong-tron-va-duong-thang-de-giai-he-co-tham-so"
section: "Phương pháp giải toán"
author: "Hoàng Tuấn Doanh (GV THPT chuyên Hưng Yên)"
issue: 358
month: "04"
year: 2007
magazine_pages: "5–6, 12"
pages: "5–6, 12"
lang: vi
permalink: /thtt/358/03-khao-sat-su-tuong-giao-cua-duong-tron-va-duong-thang-de-giai-he-co-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài toán giải và biện luận hệ có tham số tương đối phức tạp đối với học sinh, đặc biệt là hệ chứa bất phương trình. Tuy nhiên, trong một số bài tập nếu ta sử dụng phương trình và tính chất của đường tròn (hình tròn) trong mặt phẳng tọa độ để khảo sát sự tương giao giữa các hình thì bài toán nói trên trở nên đơn giản hơn rất nhiều. Sau đây xin nêu một vài thí dụ.

### Bài 1

*Tìm $a$ để hệ sau có nghiệm duy nhất:*

$$\begin{cases} x^2 + y^2 - 2x \le 2 & (1) \\ x - y + a = 0 & (2). \end{cases}$$

**Lời giải.** Ta có (1) $\Leftrightarrow (x - 1)^2 + y^2 \le 3$. Bất phương trình này biểu diễn hình tròn tâm $I(1; 0)$, bán kính $R = \sqrt{3}$ trên mặt phẳng tọa độ $Oxy$. Phương trình (2) biểu diễn một đường thẳng. Để hệ có nghiệm duy nhất thì đường thẳng $\Delta: x - y + a = 0$ tiếp xúc với đường tròn có PT $(x - 1)^2 + y^2 = 3 \Leftrightarrow d(I, \Delta) = R \Leftrightarrow \dfrac{|1 - 0 + a|}{\sqrt{2}} = \sqrt{3} \Leftrightarrow a = -1 - \sqrt{6}$ hoặc $a = -1 + \sqrt{6}$. $\square$

### Bài 2

*Tìm $m$ để hệ sau có nghiệm duy nhất:*

$$\begin{cases} x + y + \sqrt{2xy + m} \ge 1 \\ x + y \le 1. \end{cases}$$

**Lời giải.** Hệ trên tương đương với

$$\begin{cases} \sqrt{2xy + m} \ge 1 - (x + y) \\ x + y \le 1 \end{cases} \Leftrightarrow \begin{cases} 2xy + m \ge (1 - (x + y))^2 \\ x + y \le 1 \end{cases} \Leftrightarrow \begin{cases} (x - 1)^2 + (y - 1)^2 \le m + 1 & (3) \\ x + y \le 1 & (4). \end{cases}$$

Với $m + 1 \le 0$ hay $m \le -1$, hệ vô nghiệm.

Với $m + 1 > 0$ hay $m > -1$, BĐT (3) biểu diễn hình tròn tâm $I(1; 1)$, bán kính $R = \sqrt{m + 1}$ trên mặt phẳng tọa độ $Oxy$. BPT (4) biểu diễn nửa mặt phẳng bờ là đường thẳng $x + y = 1$. Hệ có nghiệm duy nhất khi và chỉ khi đường thẳng $x + y = 1$ tiếp xúc với đường tròn $(x - 1)^2 + (y - 1)^2 = m + 1$. Khi đó $\dfrac{1}{\sqrt{2}} = \sqrt{m + 1} \Leftrightarrow m = -\dfrac{1}{2}$. $\square$

### Bài 3

*Tìm $a$ để hệ sau có nghiệm:*

$$\begin{cases} 4x - 3y + 2 \le 0 \\ x^2 + y^2 = a. \end{cases}$$

**Lời giải.** Nếu $a \le 0$ thì hệ vô nghiệm. Nếu $a > 0$ thì số nghiệm của hệ (nếu có) là số giao điểm của nửa mặt phẳng biểu diễn bởi $4x - 3y + 2 \le 0$ và đường tròn tâm $O(0; 0)$, bán kính $R = \sqrt{a}$. Vậy hệ có nghiệm khi và chỉ khi $\sqrt{a} \ge OH \Leftrightarrow a \ge \dfrac{4}{25}$ (với $H$ là chân đường vuông góc hạ từ $O$ xuống đường thẳng $4x - 3y + 2 = 0$).

### Bài 4

*Cho hệ*

$$\begin{cases} (x - 1)^2 + (y - 1)^2 \le 2 & (5) \\ x - y + m = 0 & (6). \end{cases}$$

*Xác định $m$ để hệ nghiệm đúng với mọi $x \in [0; 2]$.*

**Lời giải.** Tập hợp các điểm $(x; y)$ thỏa mãn (5) là các điểm nằm trong và trên đường tròn $(x - 1)^2 + (y - 1)^2 = 2$, với tâm $I(1; 1)$ bán kính $R = \sqrt{2}$. Tập hợp các điểm $(x; y)$ thỏa mãn (6) là các điểm nằm trên đường thẳng $\Delta$ có PT $x - y + m = 0$.

Giả sử $A \in \Delta$ sao cho $x_A = 0$ thì $A(0; m)$; $B \in \Delta$ sao cho $x_B = 2$ thì $B(2; 2 + m)$. Để hệ có nghiệm với mọi $x \in [0; 2]$ thì đoạn thẳng $AB$ nằm trong đường tròn $(I; R)$. Lúc đó

$$\begin{cases} IA \le R \\ IB \le R \end{cases} \Leftrightarrow \begin{cases} (0 - 1)^2 + (m - 1)^2 \le 2 \\ (2 - 1)^2 + (2 + m - 1)^2 \le 2 \end{cases} \Leftrightarrow m = 0. \quad \square$$

### Bài 5

*Cho hệ phương trình*

$$\begin{cases} x^2 + y^2 - x = 0 & (7) \\ x + ay - a = 0 & (8). \end{cases}$$

*Tìm $a$ để hệ có hai nghiệm phân biệt.*

**Lời giải.** PT (7) $\Leftrightarrow \left(x - \dfrac{1}{2}\right)^2 + y^2 = \dfrac{1}{4}$. Vậy tập nghiệm của PT (7) là tọa độ những điểm nằm trên đường tròn tâm $I\left(\dfrac{1}{2}; 0\right)$ bán kính $R = \dfrac{1}{2}$. Tập nghiệm của PT (8) là tọa độ những điểm nằm trên đường thẳng $x + ay - a = 0$. Họ đường thẳng này luôn qua điểm $A(0; 1)$ cố định. Ta có $A$ nằm ngoài đường tròn $(I; R)$, từ $A$ dựng hai tiếp tuyến với đường tròn $(I; R)$. Phương trình hai tiếp tuyến đó là $x = 0$ và $x + \dfrac{4}{3}y - \dfrac{4}{3} = 0$ cũng luôn đi qua $A(0; 1)$.

Để hệ có hai nghiệm phân biệt thì đường thẳng $x + ay - a = 0$ phải cắt đường tròn $(I; R)$ tại hai điểm phân biệt. Vậy đường thẳng $x + ay - a = 0$ phải nằm giữa hai tiếp tuyến trên. Lúc đó $0 < a < \dfrac{4}{3}$. $\square$

### Bài tập luyện tập thêm

**Bài 1.** Tìm các số dương $a$ để hệ sau có nghiệm: $\begin{cases} x^2 + y^2 = 1 - a^2 \\ x + y > a. \end{cases}$

**Bài 2.** Tìm $a$ để mỗi hệ sau có nghiệm:
a) $\begin{cases} x^2 + y^2 = 1 - a^2 \\ x + y > a; \end{cases}$ \qquad b) $\begin{cases} \log_{x^2+y^2}(x + y) \ge 1 \\ x + 2y = a. \end{cases}$

**Bài 3.** Giả sử $(x_1; y_1)$ và $(x_2; y_2)$ là hai nghiệm của hệ $\begin{cases} x^2 + y^2 - x = 0 \\ x + ay - a = 0. \end{cases}$ Chứng minh rằng $(x_2 - x_1)^2 + (y_2 - y_1)^2 \le 1$.

**Bài 4.** Tìm $a$ để hệ sau có nghiệm duy nhất: $\begin{cases} x^2 + y^2 + 2y + 1 \le a \\ x^2 + y^2 + 2x + 1 \le a. \end{cases}$
