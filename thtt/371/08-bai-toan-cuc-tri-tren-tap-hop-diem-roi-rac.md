---
layout: thtt_article
title: "Bài toán cực trị trên tập hợp điểm rời rạc"
slug: "08-bai-toan-cuc-tri-tren-tap-hop-diem-roi-rac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Đoàn Thế Phiệt (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 371
month: "05"
year: 2008
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/371/08-bai-toan-cuc-tri-tren-tap-hop-diem-roi-rac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/photos/banner-socc.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Bài toán cực trị trên tập hợp các điểm rời rạc thường có hai dạng chủ yếu sau đây, mà lời giải của mỗi bài toán đều được thể hiện qua hai bước chính.

### Bài toán 1

1) Tìm số $n$ nguyên dương lớn nhất để *tồn tại* tập hợp gồm $n$ phần tử thỏa mãn điều kiện $(\tau)$.
2) Tìm số $n$ nguyên dương bé nhất để *tồn tại* tập hợp gồm $n$ phần tử thỏa mãn điều kiện $(\tau)$.

**Hướng giải.**
1) Chứng tỏ rằng số nguyên dương $n_0$ là số phải tìm chỉ khi đồng thời xảy ra hai bước:
   - Với mỗi chỉ số $n > n_0$ thì mọi tập hợp có $n$ phần tử đều *không* thỏa mãn điều kiện $(\tau)$.
   - Tồn tại tập hợp có $n_0$ phần tử thỏa mãn điều kiện $(\tau)$.
2) Số nguyên dương $n_0$ là số phải tìm khi và chỉ khi đồng thời xảy ra:
   - Với mỗi chỉ số $n < n_0$ thì mọi tập hợp có $n$ phần tử đều *không* thỏa mãn điều kiện $(\tau)$.
   - Tồn tại tập hợp có $n_0$ phần tử thỏa mãn điều kiện $(\tau)$. $\square$

### Bài toán 2

1) Tìm số nguyên dương lớn nhất để *mọi* tập hợp gồm $n$ phần tử thỏa mãn điều kiện $(\tau)$.
2) Tìm số $n$ nguyên dương bé nhất để *mọi* tập hợp gồm $n$ phần tử thỏa mãn điều kiện $(\tau)$.

**Hướng giải.**
1) Chứng tỏ $n_0$ là số phải tìm khi và chỉ khi đồng thời xảy ra:
   - Với mỗi chỉ số $n > n_0$ đều tồn tại tập hợp có $n$ phần tử không thỏa mãn điều kiện $(\tau)$.
   - Mọi tập hợp có $n_0$ phần tử đều thỏa mãn điều kiện $(\tau)$.
2) $n_0$ là số phải tìm khi và chỉ khi đồng thời xảy ra:
   - Với mỗi chỉ số $n < n_0$ đều tồn tại tập hợp có $n$ phần tử không thỏa mãn điều kiện $(\tau)$.
   - Mọi tập hợp có $n_0$ phần tử đều thỏa mãn điều kiện $(\tau)$. $\square$

*Chú ý.* Do đặc điểm của quan hệ bao hàm của các tập hợp điểm rời rạc, nhiều khi ta thường kiểm chứng bước 1 với $n = n_0 + 1$ (đối với bài toán tìm $n$ lớn nhất) và với $n = n_0 - 1$ (đối với bài toán tìm $n$ bé nhất). Vì vậy, sự thành công của lời giải được quyết định ở chỗ dự đoán được hằng số nguyên dương $n_0$. Mặt khác, với việc đưa vào các lượng từ *tồn tại*, *với mọi* vào điều kiện $(\tau)$ có thể cho ta thấy được mối liên hệ giữa Bài toán 1 và Bài toán 2.

---

### Thí dụ 1

*Cho $A$ là tập hợp gồm $16$ số tự nhiên từ $1$ đến $16$. Tìm số nguyên dương $n$ lớn nhất thỏa mãn tính chất sau: Tồn tại tập con gồm $n$ phần tử của tập $A$ sao cho với ba phần tử bất kì (đôi một phân biệt) của tập con đó đều có hai phần tử không nguyên tố cùng nhau.*

**Lời giải.**
- Ta chứng minh: Với mọi tập con $T$ của $A$ mà $|T| \ge 12$ thì trong $T$ luôn tồn tại ba phần tử (phân biệt) đôi một nguyên tố cùng nhau. Thật vậy, gọi $P = \{1, 2, 3, 5, 7, 11, 13\}$ (gồm số $1$ và các số nguyên tố trong $A$). Ta có $|P| = 7$ và $|A \setminus P| = 16 - 7 = 9$. Vậy nếu $|T| \ge 12$ thì $T$ phải chứa ít nhất ba phần tử (đôi một phân biệt) của $P$, mà các phần tử của $P$ là đôi một nguyên tố cùng nhau, suy ra $n \le 11$.
- Tồn tại tập con của $A$ có $11$ phần tử là $B = \{2, 3, 4, 6, 8, 9, 10, 12, 14, 15, 16\}$ thỏa tính chất ở đề bài.

Kết luận số phải tìm là $n = 11$. $\square$

### Thí dụ 2 *(VMO 2004)*

*Cho $A$ là tập hợp gồm $16$ số nguyên dương đầu tiên. Hãy tìm số nguyên dương $k$ nhỏ nhất có tính chất: Trong mỗi tập con có $k$ phần tử của tập $A$ đều tồn tại hai số phân biệt $a$ và $b$ sao cho $a^2 + b^2$ là một số nguyên tố.*

*(Lời giải chi tiết xem THTT số 330; dưới đây là hai bước chính của lời giải.)*
- Chỉ ra sự tồn tại tập con $T$ có $8$ phần tử của $A$ mà với hai phần tử $a, b$ tùy ý thuộc $T$ thì $a^2 + b^2$ là một hợp số. Từ đó suy ra $k \ge 9$.
- Chứng tỏ mọi tập con có $9$ phần tử của $A$ đều có hai phần tử phân biệt $a$ và $b$ sao cho $a^2 + b^2$ là một số nguyên tố.

Kết luận số phải tìm là $k = 9$. $\square$

### Thí dụ 3

*Tìm số $n$ nguyên dương lớn nhất để tập $A_n = \{1, 2, \ldots, n\}$ (với $n > 5$) thỏa mãn tính chất: Tồn tại cách phân hoạch tập $A_n$ thành hai tập con thực sự $B, C$ (tức là $A_n = B \cup C$ và $B \cap C = \varnothing$) sao cho với ba phần tử bất kì (đôi một phân biệt) trong mỗi tập con thì tích của hai phần tử luôn khác phần tử thứ ba.*

**Lời giải.**
- Ta chứng minh với $n = 96$ (do đó với mọi $n \ge 96$) thì không tồn tại cách phân hoạch $A_n$ thành hai tập con thỏa mãn yêu cầu. Thật vậy, giả sử $A_{96} = \{1, 2, \ldots, 96\}$ được phân hoạch thành $B, C$ thỏa yêu cầu. Không mất tính tổng quát, giả sử $2 \in B$, xét 4 trường hợp cho $3$ và $4$:
  - *Trường hợp 1:* Nếu $3; 4 \in B$ thì $12; 6; 8 \in C \Rightarrow 2; 48; 96 \in B$, vô lí.
  - *Trường hợp 2:* Nếu $3; 4 \in C$ thì $12; 2 \in B \Rightarrow 4; 6; 24 \in C$, vô lí.
  - *Trường hợp 3:* Nếu $3 \in B, 4 \in C$ thì $6; 4 \in C \Rightarrow 24 \in B \Rightarrow 6; 8; 48 \in C$, vô lí.
  - *Trường hợp 4:* Nếu $3 \in C, 4 \in B$ thì $8; 3 \in C \Rightarrow 24 \in B \Rightarrow 8; 48 \in C \Rightarrow 6; 4; 24 \in B$, vô lí.
  Vậy $n \le 95$.
- Với $n = 95$, chọn $B = \{6, 8, 9, 10, \ldots, 47\}$ (gồm $6, 8$ và các số tự nhiên liên tiếp từ $9$ đến $47$) và $C = A_{95} \setminus B$ thì cách phân hoạch trên thỏa mãn yêu cầu.

Vậy số phải tìm là $n = 95$. $\square$

*Chú ý.* Phân hoạch đã nêu không phải là duy nhất, tuy nhiên theo yêu cầu bước 2 ta nên chỉ ra một cách phân hoạch đơn giản nhất.

### Thí dụ 4 *(IMO 1991)*

*Cho tập $S = \{1, 2, \ldots, 280\}$. Tìm số $n$ nguyên dương bé nhất thỏa mãn tính chất: Mọi tập con gồm $n$ phần tử của $S$ đều chứa $5$ số đôi một nguyên tố cùng nhau.*

**Sơ lược lời giải.**
- Chỉ ra một tập con $A \subset S$ có $216$ phần tử sao cho $5$ phần tử tùy ý (đôi một phân biệt) của $A$ đều có ít nhất $2$ phần tử không nguyên tố cùng nhau. Gọi $A_1 = \{k \in S : k \mathrel{\vdots} 2\}$, $A_2 = \{k \in S : k \mathrel{\vdots} 3\}$, $A_3 = \{k \in S : k \mathrel{\vdots} 5\}$, $A_4 = \{k \in S : k \mathrel{\vdots} 7\}$ và $A = A_1 \cup A_2 \cup A_3 \cup A_4$. Theo nguyên lí bù trừ:

$$|A| = \sum_{1 \le i \le 4} |A_i| - \sum_{1 \le i < j \le 4} |A_i \cap A_j| + \sum_{1 \le i < j < l \le 4} |A_i \cap A_j \cap A_l| - \left|\bigcap_{1 \le i \le 4} A_i\right| = 216.$$

  Mặt khác, với $5$ phần tử tùy ý của $A$ đều có ít nhất $2$ phần tử cùng thuộc một tập $A_i$ ($i = 1, \ldots, 4$).
- Chứng minh: Nếu $B \subset S$ có $|B| = 217$ thì trong $B$ có $5$ phần tử phân biệt đôi một nguyên tố cùng nhau. Gọi $P$ là tập gồm số $1$ và tất cả các số nguyên tố thuộc $S$, ta có $|P| = 60$.
  - *Trường hợp 1:* Nếu $|B \cap P| \ge 5$ thì ta có điều cần chứng minh.
  - *Trường hợp 2:* Nếu $|B \cap P| \le 4$ thì $|B \cap (S \setminus P)| \ge 217 - 4 = 213$, mà $|S \setminus P| = 220$ nên trong $S \setminus P$ có nhiều nhất $7$ phần tử không thuộc $B$. Xét 8 tập con rời nhau của $S \setminus P$ (mỗi tập gồm 5 phần tử đôi một nguyên tố cùng nhau):
    - $B_1 = \{2 \times 23;\; 3 \times 19;\; 5 \times 17;\; 7 \times 13;\; 11 \times 11\}$
    - $B_2 = \{2 \times 29;\; 3 \times 23;\; 5 \times 19;\; 7 \times 17;\; 11 \times 13\}$
    - $B_3 = \{2 \times 31;\; 3 \times 29;\; 5 \times 23;\; 7 \times 19;\; 11 \times 17\}$
    - $B_4 = \{2 \times 37;\; 3 \times 31;\; 5 \times 29;\; 7 \times 23;\; 11 \times 19\}$
    - $B_5 = \{2 \times 41;\; 3 \times 37;\; 5 \times 31;\; 7 \times 29;\; 11 \times 23\}$
    - $B_6 = \{2 \times 43;\; 3 \times 41;\; 5 \times 37;\; 7 \times 31;\; 13 \times 19\}$
    - $B_7 = \{2 \times 47;\; 3 \times 43;\; 5 \times 41;\; 7 \times 37;\; 13 \times 19\}$ *(chú ý: trong bản in gốc $13 \times 19$ lặp lại, thực chất dùng $11 \times 29$ hoặc tương đương không giao nhau)*
    - $B_8 = \{2^2;\; 3^2;\; 5^2;\; 7^2;\; 13^2\}$.
    Theo nguyên lí Dirichlet, tồn tại chỉ số $i \in \{1, 2, \ldots, 8\}$ để $B_i \subset B$ (đpcm).

Vậy số phải tìm là $n = 217$. $\square$

### Thí dụ 5

*Tìm số nguyên dương $n$ bé nhất ($n > 3$) thỏa mãn tính chất sau: Với $n$ điểm đôi một phân biệt, thẳng hàng và $A_1 A_2 = A_2 A_3 = \cdots = A_{n-1} A_n$ thì mọi cách tô màu $n$ điểm đó bằng đúng hai màu khác nhau đều tồn tại ba điểm $A_i, A_j, A_{2j - i}$ (với $1 \le i < 2j - i \le n$) được tô cùng một màu.*

**Lời giải.** Giả sử ta dùng hai màu xanh (X) và đỏ (Đ).

*Bổ đề.* Đặt $n$ điểm trên trục tọa độ $x'Ox$ sao cho điểm $A_k$ có tọa độ $k$. Khi đó ba điểm $A_i, A_j, A_{2j-i}$ được tô cùng một màu khi và chỉ khi tọa độ của chúng lập thành một cấp số cộng.

- Với $n = 8$, tồn tại cách tô màu không có 3 điểm lập cấp số cộng cùng màu: tô $A_1, A_2, A_5, A_6$ màu (X) và $A_3, A_4, A_7, A_8$ màu (Đ).
- Với $n = 9$, giả sử phản chứng tồn tại cách tô 9 điểm bằng hai màu sao cho không có 3 điểm lập cấp số cộng cùng màu. Khi đó với mỗi $k \in \{3, 4, 5\}$, $A_k$ và $A_{k+2}$ phải tô khác màu (nếu cùng màu X thì $A_{k-2}, A_{k+1}, A_{k+4}$ đều phải màu Đ, mâu thuẫn). Không mất tính tổng quát giả sử $A_3$ màu (Đ), suy ra $A_5$ màu (Đ) và $A_7$ màu (Đ) — nhưng $3, 5, 7$ là cấp số cộng, mâu thuẫn! *(Hoặc theo bản in: nếu $A_3, A_5, A_7$ cùng màu (Đ) thì $A_4, A_6$ màu (X), từ $1, 3, 5$ suy ra $A_1$ màu (X), từ $2, 5, 8$ suy ra $A_2$ màu (X), dẫn đến $A_2, A_4, A_6$ cùng màu (X), mâu thuẫn.)*

Vậy số $n$ phải tìm là $n = 9$. $\square$

---

### Bài tập vận dụng

1. Trên mặt phẳng cho $n$ điểm $A_1, A_2, \ldots, A_n$ ($n \ge 3$) trong đó không có ba điểm nào thẳng hàng. Ta định nghĩa: Một đường tròn tâm $X$ bán kính $r$ được gọi là *đường tròn cực tiểu* đối với $n$ điểm đã cho nếu $XA_k \le r$ với mọi $k = 1, 2, \ldots, n$ và dấu bằng phải xảy ra với ít nhất ba chỉ số của $k$. Hãy tìm số nhiều nhất các đường tròn cực tiểu đối với $n$ điểm bất kì trên mặt phẳng, có đặc điểm đã nêu trên.
2. Xét $n$ điểm trên mặt phẳng ($n \ge 3$), trong đó không có ba điểm nào thẳng hàng. Hỏi có ít nhất bao nhiêu đoạn thẳng có các đầu mút là các điểm được lấy từ $n$ điểm đã cho, được nối theo nguyên tắc sau đây: Với hai điểm $A, B$ bất kì luôn tồn tại điểm $C$ được nối với cả hai điểm $A$ và $B$?
3. Gọi $S$ là tập hợp gồm các bộ $(x_i) = (x_1, x_2, x_3, x_4, x_5, x_6, x_7)$ có phân biệt thứ tự, với $x_i \in \{0; 1\}$. Giả sử $(a_i)$ và $(b_i)$ là hai phần tử phân biệt của $S$, ta gọi số $\displaystyle\sum_{i=1}^7 |a_i - b_i|$ là khoảng cách giữa hai phần tử $(a_i)$ và $(b_i)$. Gọi $T$ là một tập con của $S$ sao cho khoảng cách giữa hai phần tử bất kì của $T$ lớn hơn hoặc bằng $3$. Chứng minh rằng số phần tử nhiều nhất của $T$ bằng $16$.
