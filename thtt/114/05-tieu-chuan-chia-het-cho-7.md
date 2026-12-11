---
layout: thtt_article
title: "Tiêu chuẩn chia hết cho 7"
slug: "05-tieu-chuan-chia-het-cho-7"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đỗ Minh Từ"
issue: 114
month: "5–6"
year: 1980
magazine_pages: "12–13"
lang: vi
permalink: /thtt/114/05-tieu-chuan-chia-het-cho-7/
---

Trong chương trình toán phổ thông người ta đã nêu lên các tiêu chuẩn chia hết của các số tự nhiên cho $2, 3, 4, 5, 6, 8, 9$. Chúng ta hãy nhắc lại ở đây các tiêu chuẩn đó. Với chú ý rằng mọi số tự nhiên $n$ đều viết được dưới các dạng:

$$
\begin{aligned}
n &= 10a + b \quad \text{với } 0 \le b \le 9, \\
n &= 100c + d \quad \text{với } 0 \le d \le 99, \\
n &= 1000e + f \quad \text{với } 0 \le f \le 999, \\
n &= c_k 10^k + c_{k-1} 10^{k-1} + \dots + c_2 10^2 + c_1 10 + c_0,
\end{aligned}
$$

ta có thể phát biểu các tiêu chuẩn chia hết đã biết như sau:

- Số tự nhiên $n = 10a + b$ chia hết cho $2$ (tương ứng $5$) khi và chỉ khi $b$ chia hết cho $2$ (tương ứng $5$).
- Số tự nhiên $n = 100c + d$ chia hết cho $4$ khi và chỉ khi $d$ chia hết cho $4$.
- Số tự nhiên $n = 1000e + f$ chia hết cho $8$ khi và chỉ khi $f$ chia hết cho $8$.
- Số tự nhiên $n = c_k 10^k + c_{k-1} 10^{k-1} + \dots + c_2 10^2 + c_1 10 + c_0$ chia hết cho $3$ (tương ứng $9$) khi và chỉ khi $c_k + c_{k-1} + \dots + c_2 + c_1 + c_0$ chia hết cho $3$ (tương ứng $9$).
- Số tự nhiên $n$ chia hết cho $6$ khi và chỉ khi $n$ đồng thời chia hết cho $2$ và cho $3$.

Như vậy là chúng ta đã biết các tiêu chuẩn chia hết của các số tự nhiên cho một số tự nhiên gồm một chữ số bất kỳ trừ số $7$. Ta hãy đặt vấn đề tìm tiêu chuẩn chia hết của các số tự nhiên cho $7$.

Nếu số tự nhiên $n = 10a + b$ chia hết cho $7$ thì phải có một số tự nhiên $k$ sao cho:

$$
10a + b = 7k \tag{1}
$$

từ đó suy ra:

$$
10a + 50b = 7k - b + 50b
$$

hay

$$
10(a + 5b) = 7(k + 7b). \tag{2}
$$

Đẳng thức (2) chứng tỏ rằng $7(k + 7b)$ chia hết cho $10$, nhưng $7$ và $10$ nguyên tố cùng nhau, nên phải có một số tự nhiên $h$ sao cho:

$$
k + 7b = 10h. \tag{3}
$$

Thế (3) vào (2) và giản ước cho $10$ ta được:

$$
a + 5b = 7h. \tag{4}
$$

Đẳng thức (4) chứng tỏ $a + 5b$ chia hết cho $7$. Vậy ta đã tìm được điều kiện cần để cho số tự nhiên $n = 10a + b$ chia hết cho $7$ là số tự nhiên $n' = a + 5b$ chia hết cho $7$.

Điều kiện đó cũng là đủ. Thật vậy: Nếu $a + 5b = 7h$ thì $10(a + 5b) = 70h$, suy ra

$$
10a + b = 70h - 49b = 7(10h - 7b) = 7k,
$$

với $k = 10h - 7b$ (là một số nguyên).

Vậy:

$$
n = 10a + b \;\vdots\; 7 \iff n' = a + 5b \;\vdots\; 7.
$$

**Ví dụ:**

a) $274 \longrightarrow 27 + 20 = 47$. $47$ không chia hết cho $7$. Vậy $274$ không chia hết cho $7$.

b) $198492 \longrightarrow 19849 + 10 = 19859 \longrightarrow 1985 + 45 = 2030 \longrightarrow 203 + 0 = 203 \longrightarrow 20 + 15 = 35$. Vậy $198492$ chia hết cho $7$.

Vận dụng liên tiếp tiêu chuẩn trên đây bao giờ ta cũng đưa được việc xét tính chia hết cho $7$ của một số tự nhiên $n$ bất kỳ về việc xét tính chia hết cho $7$ của số tự nhiên $n'$ gồm nhiều lắm là $2$ chữ số. Thật vậy:

Nếu $n = 10a + b > 49$, tức là $a > 4$ và $0 \le b \le 9$, thì $9a > 4b$, suy ra

$$
10a + b > a + 5b,
$$

nghĩa là ta đưa việc xét mỗi số tự nhiên $n = 10a + b > 49$ về xét số tự nhiên $n' = a + 5b < n$.

Còn nếu $n = 10a + b \le 49$, tức là $a \le 4$ và $0 \le b \le 9$, thì:

$$
0 \le n' = a + 5b \le 4 + 45 = 49.
$$

Tiêu chuẩn chia hết cho $7$ vừa tìm được, thực ra không phải là duy nhất. Chẳng hạn chúng ta có tiêu chuẩn sau:

$$
n = 10a + b \;\vdots\; 7 \iff n' = a - 2b \;\vdots\; 7.
$$

**Ví dụ** *(lấy lại ví dụ b) đã nêu ở trên):*

$$
198492 \longrightarrow 19849 - 4 = 19845 \longrightarrow 1984 - 10 = 1974 \longrightarrow 197 - 8 = 189 \longrightarrow 18 - 18 = 0.
$$

Vậy $198492$ chia hết cho $7$.

Chúng tôi xin nhường cho bạn đọc tự chứng minh lấy tiêu chuẩn vừa nêu.
