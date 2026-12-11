---
layout: thtt_article
title: "Sử dụng nguyên lí bù trừ của tập hợp để giải một số dạng toán số học"
slug: "08-su-dung-nguyen-li-bu-tru-cua-tap-hop-de-giai-toan-so-hoc"
section: "Phương pháp giải toán"
author: "Trịnh Đào Chiến (Sở GD–ĐT Gia Lai), Lê Văn Tám (Trường CĐSP Gia Lai)"
issue: 392
month: "02"
year: 2010
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/392/08-su-dung-nguyen-li-bu-tru-cua-tap-hop-de-giai-toan-so-hoc/
---

Các bạn thân mến! Công thức xác định số phần tử của hợp một số tập hợp hữu hạn thường được dùng trong nhiều bài toán đếm. Một trong những công thức đó là Nguyên lí bù trừ (NLBT) của tập hợp. Sử dụng nguyên lí này và phối hợp một số phương pháp khác trên tập hợp, chẳng hạn phương pháp ánh xạ, ta có thể giải được một số dạng toán, đặc biệt đối với các bài toán về số học. Trong bài ta kí hiệu $|A|$ là số phần tử của tập hợp hữu hạn $A$.

### I. Nguyên lí bù trừ

- Đối với hai tập hợp hữu hạn $A$ và $B$ ta có: $|A \cup B| = |A| + |B| - |A \cap B|$.
- Đối với ba tập hợp hữu hạn $A, B$ và $C$, ta có:

$$|A \cup B \cup C| = |A| + |B| + |C| - \big(|A \cap B| + |A \cap C| + |B \cap C|\big) + |A \cap B \cap C|.$$

- Tổng quát, cho $A_1, A_2, \dots, A_n$ là các tập hợp hữu hạn. Khi đó:

$$\left|\bigcup_{i=1}^{n} A_i\right| = \sum_{i=1}^{n} |A_i| - \sum_{1 \le i < j \le n} |A_i \cap A_j| + \sum_{1 \le i < j < k \le n} |A_i \cap A_j \cap A_k| - \dots + (-1)^{n+1}\left|\bigcap_{i=1}^{n} A_i\right|.$$

### II. Áp dụng

#### Thí dụ 1

*Cho tập hợp $S = \{1, 2, \dots, 280\}$. Đặt $A_1 = \{k \in S \mid k \vdots 2\}$; $A_2 = \{k \in S \mid k \vdots 3\}$; $A_3 = \{k \in S \mid k \vdots 5\}$; $A_4 = \{k \in S \mid k \vdots 7\}$; $A = A_1 \cup A_2 \cup A_3 \cup A_4$.*

*a) Chứng minh rằng cứ 5 phần tử tùy ý khác nhau từng đôi một của $A$ thì có ít nhất hai số không nguyên tố cùng nhau.*

*b) Tính $|A|$.*

**Lời giải.** a) Sử dụng Nguyên lí Dirichlet, với 5 phần tử phân vào 4 tập hợp.

b) Áp dụng NLBT, ta có:

$$|A| = |A_1 \cup A_2 \cup A_3 \cup A_4| = (|A_1| + \dots + |A_4|) - (|A_1 \cap A_2| + \dots + |A_3 \cap A_4|) + (|A_1 \cap A_2 \cap A_3| + \dots + |A_2 \cap A_3 \cap A_4|) - |A_1 \cap A_2 \cap A_3 \cap A_4| = 216. \quad \blacksquare$$

#### Thí dụ 2

*Một hoán vị $\{x_1, x_2, \dots, x_{2n}\}$ của tập hợp $\{1, 2, \dots, 2n\}$ với $n$ nguyên dương, được gọi là có tính chất $P$ nếu $|x_i - x_{i+1}| = n$, với ít nhất một giá trị $i \in \{1, 2, \dots, 2n - 1\}$. Chứng minh rằng với mỗi số $n$, số hoán vị có tính chất $P$ lớn hơn số hoán vị không có tính chất $P$.*

**Lời giải.** Đặt $M = \{1, 2, \dots, n, n+1, n+2, \dots, 2n\}$. Gọi $A_k$ là tập tất cả các hoán vị của $M$ sao cho trong các hoán vị đó, hai phần tử $k$ và $k + n$ đứng kề nhau. Gọi $A$ là tập tất cả các hoán vị có tính chất $P$. Ta thấy $A = \bigcup_k A_k$ nên:

$$|A| = \left|\bigcup_k A_k\right| = \sum_k |A_k| - \sum_{k < h} |A_k \cap A_h| + \sum_{k < h < m} |A_k \cap A_h \cap A_m| - \dots$$

Vì đây là tổng các số hạng của dãy đơn điệu giảm và đan dấu nhau nên:

$$|A| \ge \sum_k |A_k| - \sum_{k < h} |A_k \cap A_h|.$$

Ngoài ra $|A_k| = 2(2n - 1)!$ và $|A_k \cap A_h| = 4(2n - 2)!$. Do đó:

$$|A| \ge (2n - 2)!\left(2n(2n - 1) - \frac{n(n - 1)}{2} \cdot 4\right) = 2n^2(2n - 2)! > \frac{(2n)!}{2}. \quad \blacksquare$$

#### Thí dụ 3

*Cho hai số nguyên dương $m$ và $n$ sao cho $n + 2$ chia hết cho $m$. Hãy tính số các bộ ba số nguyên dương $(x, y, z)$ sao cho tổng $x + y + z$ chia hết cho $m$, trong đó mỗi số $x, y, z$ đều không lớn hơn $n$.*

**Lời giải.** Đặt $k = \dfrac{n + 2}{m} \in \mathbb{N}^*$. Ta có $n = km - 2$. Xét các tập hợp: $D = \{km - 1, km\}$; $E = \{1, 2, \dots, km\}$;

$$A = \{(x, y, z) \mid x, y, z \in E \setminus D;\; x + y + z \vdots m\};$$

$$B = \{(x, y, z) \mid x, y, z \in E;\; x + y + z \vdots m\};$$

$$C = \{(x, y, z) \mid x, y, z \in E;\; x \in D \text{ hoặc } y \in D \text{ hoặc } z \in D;\; x + y + z \vdots m\}.$$

Dễ thấy $|A| = |B| - |C|$.
- **Tính $|B|$:** Có $km$ cách chọn $x \in E$, $km$ cách chọn $y \in E$, và với mỗi cách chọn $x, y$ có $k$ cách chọn $z \in E$ sao cho $x + y + z \vdots m$. Do đó $|B| = km \cdot km \cdot k = k^3 m^2$.
- **Tính $|C|$:** Đặt $X = \{(x, y, z) \mid x \in D, y \in E, z \in E, x + y + z \vdots m\}$, tương tự cho $Y, Z$. Khi đó $C = X \cup Y \cup Z$, suy ra $|C| = |X| + |Y| + |Z| - |X \cap Y| - |X \cap Z| - |Y \cap Z| + |X \cap Y \cap Z|$. Ta tính được $|X| = |Y| = |Z| = 2k^2 m$, $|X \cap Y| = |X \cap Z| = |Y \cap Z| = 4k$, và

$$|X \cap Y \cap Z| = \tau(m) = \begin{cases} 2^{4-m} & \text{với } m = 1, 2, 3 \\ 1 & \text{với } m > 3. \end{cases} \qquad (*)$$

Do đó $|C| = 6k^2 m - 12k + \tau(m)$. Thay $k = \dfrac{n + 2}{m}$ được:

$$|A| = |B| - |C| = \frac{n^3 + 8}{m} - \tau(m), \quad \text{với } \tau(m) \text{ xác định bởi } (*). \quad \blacksquare$$

*Chú ý.* Đôi khi NLBT còn được phối hợp với phương pháp ánh xạ để giải quyết những bài toán phức tạp hơn.

#### Thí dụ 4 *(Ucraina 1996)*

*Gọi $M$ là tập tất cả các số nguyên dương (viết theo hệ thập phân) có $n$ chữ số $1$, $n$ chữ số $2$ và không còn chữ số nào khác; $N$ là tập tất cả các số nguyên dương có $n$ chữ số thuộc tập $\{1, 2, 3, 4\}$ và số chữ số $1$ bằng số chữ số $2$. Chứng minh rằng $|M| = |N| = C_{2n}^n$.*

**Lời giải.** Ta chứng minh tồn tại một song ánh từ $N$ vào $M$. Số có $n$ chữ số gồm các chữ số $1, 2, 3, 4$ và số chữ số $1$ bằng số chữ số $2$ được "nhân đôi" thành số có $2n$ chữ số theo quy tắc: Đầu tiên, hai phiên bản của số này được viết kề nhau thành số có $2n$ chữ số; sau đó, các chữ số $3$ ở $n$ chữ số đầu được đổi thành chữ số $1$, các chữ số $3$ ở $n$ chữ số sau được đổi thành chữ số $2$. Tương tự, các chữ số $4$ ở $n$ chữ số đầu được đổi thành chữ số $2$, các chữ số $4$ ở $n$ chữ số sau được đổi thành chữ số $1$. Như thế, ta thu được một số có đúng $n$ số $1$ và $n$ số $2$. Rõ ràng đây là một đơn ánh.

Để chứng minh đây là một song ánh, ta xây dựng ánh xạ ngược: Với một số có $n$ chữ số $1$ và $n$ chữ số $2$, ta cắt $n$ chữ số đầu và $n$ chữ số cuối đặt "song song" rồi thực hiện phép "cộng" theo quy tắc: $1 + 1 = 1$; $2 + 2 = 2$; $1 + 2 = 3$; $2 + 1 = 4$. Ta sẽ thu được một số có $n$ chữ số thuộc $\{1, 2, 3, 4\}$ với số chữ số $1$ bằng số chữ số $2$. Vậy $|M| = |N| = C_{2n}^n$. $\blacksquare$

#### Thí dụ 5

*Hãy giải bài toán ở Thí dụ 2 bằng cách kết hợp với phương pháp ánh xạ.*

**Lời giải.** Với mỗi số $n$, ta chia các số $1, 2, \dots, 2n$ thành $n$ cặp: $(1; n+1), (2; n+2), \dots, (n; 2n)$. Giả sử $\{x_1, \dots, x_{k-1}, x_k, x_{k+1}, \dots, x_{2n}\}$ là hoán vị bất kì không có tính chất $P$. Xét phần tử $x_{2n}$, chọn $x_k$ là phần tử cùng cặp với $x_{2n}$. Đặt tương ứng hoán vị vừa xét với hoán vị có tính chất $P$ là $\{x_1, \dots, x_k, x_{2n}, x_{2n-1}, \dots, x_{k+1}\}$. Kiểm tra được rằng tương ứng này là một đơn ánh và không phải là toàn ánh. Suy ra điều phải chứng minh. $\blacksquare$

#### Thí dụ 6 *(VMO-1995, Bảng B)*

*Hỏi từ các số $1, 2, 3, 4, 5$ có thể lập được bao nhiêu số có $10$ chữ số thỏa mãn đồng thời các điều kiện sau:*

1. *Trong mỗi số, mỗi chữ số có mặt đúng hai lần;*
2. *Trong mỗi số, hai chữ số giống nhau không đứng cạnh nhau?*

**Lời giải.** Gọi $s$ là số cần tìm và $A$ là tập gồm tất cả các số có $10$ chữ số thỏa mãn điều kiện 1). Với mỗi $i = \overline{1, 5}$, kí hiệu $A_i$ là tập gồm tất cả các số thuộc $A$ mà trong mỗi số đều có hai chữ số $i$ đứng cạnh nhau. Khi đó, theo NLBT:

$$s = \left|A \setminus \bigcup_{i=1}^{5} A_i\right| = |A| - \sum_{i=1}^{5}|A_i| + \sum_{1 \le i_1 < i_2 \le 5}|A_{i_1} \cap A_{i_2}| - \sum_{1 \le i_1 < i_2 < i_3 \le 5}|A_{i_1} \cap A_{i_2} \cap A_{i_3}| + \sum_{1 \le i_1 < i_2 < i_3 < i_4 \le 5}|A_{i_1} \cap A_{i_2} \cap A_{i_3} \cap A_{i_4}| - \left|\bigcap_{i=1}^{5} A_i\right| \qquad (1)$$

Ta có $|A| = \dfrac{10!}{2^5}$ $(2)$. Xét $k \in \{1, 2, 3, 4, 5\}$ và bộ $(i_1, \dots, i_k)$ với $1 \le i_1 < \dots < i_k \le 5$. Bằng cách bỏ đồng thời ở mỗi số $a \in A_{i_1} \cap \dots \cap A_{i_k}$ một chữ số $i_1, \dots, i_k$, ta thiết lập được song ánh đến tập $T$ các số có $10 - k$ chữ số tương ứng, nên:

$$|A_{i_1} \cap A_{i_2} \cap \dots \cap A_{i_k}| = |T| = \frac{(10 - k)!}{2^{5-k}} \qquad (3)$$

Từ $(1)$, $(2)$ và $(3)$, ta có:

$$s = \frac{10!}{2^5} - C_5^1 \cdot \frac{9!}{2^4} + C_5^2 \cdot \frac{8!}{2^3} - C_5^3 \cdot \frac{7!}{2^2} + C_5^4 \cdot \frac{6!}{2^1} - \frac{5!}{2^0} = 39480. \quad \blacksquare$$

### III. Bài tập

1. Có $n$ người xếp thành một hàng dọc. Hỏi với một số nguyên dương $k \le \left[\dfrac{n}{2}\right]$ cho trước có bao nhiêu cách chọn ra $k$ người từ $n$ người trên sao cho không có hai người đứng kề nhau được chọn.
2. Tập hợp các số $1, 2, \dots, 100$ được chia thành bảy tập hợp con. Chứng minh rằng có ít nhất một trong các tập hợp con ấy tìm được hoặc 4 số $a, b, c, d$ sao cho $a + b = c + d$, hoặc ba số $e, f, g$ sao cho $e + f = 2g$.
3. *(Bài đề nghị cho IMO của Trung Quốc năm 1991)* Cho $S = \{1, 2, 3, \dots, 280\}$. Tìm số tự nhiên $n$ nhỏ nhất sao cho mọi tập hợp con gồm $n$ phần tử của $S$ đều chứa năm số đôi một nguyên tố cùng nhau.
4. Cho ba số nguyên dương $m, n, p$ sao cho $n + 1$ chia hết cho $m$. Hãy tìm công thức tính số các bộ $(x_1, x_2, \dots, x_p)$ gồm $p$ số nguyên dương sao cho tổng $x_1 + x_2 + \dots + x_p$ chia hết cho $m$, trong đó mỗi số $x_1, x_2, \dots, x_p$ đều không lớn hơn $n$.
5. *(VMO-1995)* Cho số nguyên $n \ge 2$ và cho một đa giác đều $2n$ đỉnh. Người ta tô tất cả các đỉnh của đa giác đều đó bởi $n$ màu sao cho: (1) Mỗi đỉnh được tô bởi một màu; (2) Mỗi màu được dùng để tô cho đúng hai đỉnh không kề nhau. Hai cách tô màu được gọi là tương đương nếu cách tô màu này có thể nhận được từ cách tô màu kia nhờ một phép quay quanh tâm của đa giác đều đã cho. Hỏi có tất cả bao nhiêu cách tô màu đôi một không tương đương?
