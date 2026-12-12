---
layout: thtt_article
title: "Sử dụng ma trận liên kết trong giải các bài toán tổ hợp"
slug: 11-su-dung-ma-tran-lien-ket-trong-cac-bai-toan-to-hop
section: "Phương pháp giải toán"
author: "Lê Kim Chung (GV THPT chuyên Lê Quý Đôn, Bà Rịa – Vũng Tàu)"
issue: 491
month: "05"
year: 2018
magazine_pages: "36–41"
pages: [38, 39, 40, 41, 42, 43]
lang: vi
permalink: /thtt/491/11-su-dung-ma-tran-lien-ket-trong-cac-bai-toan-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Tập hợp gồm $m \cdot n$ số thực xếp thành $m$ hàng và $n$ cột được gọi là một ma trận cỡ $m \times n$. Phần tử nằm ở hàng $i$, cột $j$ kí hiệu là $a_{ij}$, ma trận kí hiệu là $(a_{ij})_{m \times n}$. Giả sử có hai tập hợp $X = \{x_1, \dots, x_m\}$, $Y = \{y_1, \dots, y_n\}$ trong đó mối quan hệ giữa $x_i$ và $y_j$ được lượng hóa bởi $a_{ij}$. Khi đó $A = (a_{ij})$ gọi là *ma trận liên kết*. Bằng cách xem xét mối liên hệ của các phần tử trong ma trận $A$, ta có thể đi đến lời giải của nhiều bài toán tổ hợp.

## I. Dựa vào mối quan hệ của các số hạng trong ma trận để giải toán

### Bài toán 1 *(IMO 2016)*
Tìm các số tự nhiên $n$ sao cho trong mỗi ô vuông của bảng $n \times n$ có thể viết đúng một chữ cái trong $\{I, M, O\}$ thỏa mãn:
1. Trên mỗi hàng, mỗi cột có đúng $\dfrac{1}{3}$ ô viết chữ $I$, $\dfrac{1}{3}$ ô viết chữ $M$, $\dfrac{1}{3}$ ô viết chữ $O$.
2. Trên mỗi đường chéo mà số ô chia hết cho $3$ cũng có đúng $\dfrac{1}{3}$ ô viết chữ $I$, $\dfrac{1}{3}$ ô viết chữ $M$ và $\dfrac{1}{3}$ ô viết chữ $O$.

**Lời giải.** Từ giả thiết suy ra $n \vdots 3$. Ta chứng minh $n \vdots 9$.
- Nếu $n = 9k$, ghép $k^2$ bảng $9 \times 9$ tuần hoàn khối $3 \times 3$ gồm ba hàng `I M O I M O I M O`, ba hàng `M O I M O I M O I`, ba hàng `O I M O I M O I M` thì thỏa mãn.
- Giả sử có một cách viết thỏa mãn. Đặt $a_{ij} = 1$ nếu ô $(i; j)$ viết chữ $I$, $a_{ij} = -1$ nếu viết chữ $M$, và $a_{ij} = 0$ nếu viết chữ $O$. Khi đó ma trận $A$ cỡ $n \times n$ có tổng mỗi hàng, mỗi cột bằng $0$. Với $n = 3m$, chia $A$ thành $3 \times 3$ khối vuông cỡ $m \times m$: $A = (A_{ij})_{3 \times 3}$. Từ tính chất của $A$ dễ chứng minh tổng các phần tử của $A_{22}$ bằng $0$, hay số chữ $I$ và chữ $M$ trong $A_{22}$ bằng nhau. Lập luận tương tự cho thấy số chữ $I, M, O$ trong $A_{22}$ bằng nhau, suy ra $m \vdots 3$, vậy $n \vdots 9$.

### Bài toán 2 *(Chọn đội tuyển PTNK – ĐHQG TP.HCM)*
Trong một hệ thống máy tính, mỗi máy kết nối trực tiếp với ít nhất $30\%$ số máy khác. Khi một máy bị virus, nó chỉ kịp lây sang các máy kết nối trực tiếp với nó. Chứng minh kẻ tấn công luôn chọn được 2 máy sao cho nếu thả virus vào hai máy đó thì ít nhất $50\%$ máy bị nhiễm.

**Lời giải.** Không mất tính tổng quát giả sử hệ thống có 100 máy. Đặt $a_{ij} = 1$ nếu máy $i, j$ kết nối trực tiếp ($i \neq j$), $a_{ij} = 0$ trong trường hợp còn lại. Ma trận $A$ cỡ $100 \times 100$ đối xứng có mỗi hàng, mỗi cột ít nhất 30 số 1. Gọi $m$ là hàng có nhiều số 1 nhất với $k$ số 1.
- Nếu $k \ge 50$ thì hiển nhiên.
- Nếu $30 \le k < 50$, đánh số lại để máy $m$ là máy $k + 1$ nối với các máy $1, \dots, k$. Chia phần còn lại thành các khối $B_{k \times k}$, $C_{k \times (99-k)}$, $D_{(99-k) \times (99-k)}$, $E_{(99-k) \times k}$. Nếu $D$ có một cột $j$ chứa ít nhất $50 - k$ số 1 thì chọn máy $j$ và $k + 1$. Nếu mọi cột của $D$ có ít hơn $50 - k$ số 1, tổng số 1 trong $C$ lớn hơn $(99 - k)(k - 20)$, nên tồn tại hàng $i$ của $C$ có số số 1 không ít hơn $\left\lfloor \dfrac{(99 - k)(k - 20)}{k}\right\rfloor + 1 \ge 50 - k$ ($\forall 30 \le k < 50$). Thả virus vào máy $k + 1$ và $i$ thu được đpcm.

### Bài toán 3 *(Chọn đội tuyển Bà Rịa – Vũng Tàu)*
Cho $n \in \mathbb{N}^*$. Tìm số các hoán vị $f$ của $\{1, 2, \dots, n\}$ sao cho $T = \sum_{i=1}^n |f(i) - i|$ lớn nhất.

**Lời giải.** Xét ma trận $A = (a_{ij})$ với $a_{ij} = |j - i|$. Bài toán tương đương chọn $n$ phần tử (mỗi hàng, mỗi cột đúng 1 phần tử) có tổng lớn nhất.
- **TH1:** $n = 2m$ chẵn. Chia $A = \begin{pmatrix} B & C \\ D & E \end{pmatrix}$ thành bốn khối $m \times m$. Mọi cách chọn $m$ phần tử độc lập từ $C$ (hoặc $D$) đều có tổng bằng $m^2$. Nếu chọn một phần tử ở $B$ thì phải có một phần tử ở $E$, khi đó tổng $T' < 2m^2$. Vậy $T$ lớn nhất bằng $2m^2$ khi $f(\{1, \dots, m\}) = \{m + 1, \dots, n\}$ và ngược lại, có $\left(\dfrac{n}{2}!\right)^2$ hoán vị.
- **TH2:** $n = 2m + 1$ lẻ. Lập luận tương tự, tổng số hoán vị tối ưu là $2(m + 1)!m! - (m!)^2 = (m!)^2(2m + 1) = n\left(\left\lfloor\dfrac{n}{2}\right\rfloor!\right)^2$.

### Bài toán 4 *(IMO 2005)*
Trong một cuộc thi toán có $n \ge 5$ thí sinh và $6$ bài toán. Biết rằng với mỗi hai bài toán có nhiều hơn $\dfrac{2}{5}n$ thí sinh cùng giải được và không ai giải được cả 6 bài. Chứng minh có ít nhất hai thí sinh giải được đúng 5 bài.

**Lời giải.** Lập ma trận $A = (a_{ij})_{6 \times n}$ với $a_{ij} = 1$ nếu thí sinh $j$ giải được bài $i$. Giả sử có nhiều nhất 1 thí sinh giải được 5 bài, còn lại tối đa 4 bài. Đếm số cặp số 1 trên cùng một cột, gọi là $T$: $T \le (n - 1)C_4^2 + C_5^2 = 6n + 4$ $(1)$. Đặt $n = 5p + k$ ($k \in \{0, 1, 2, 3, 4\}$). Do mỗi cặp hàng có hơn $\dfrac{2}{5}n$ cột chung: với $k = 0, 1, 3, 4$ dễ dàng dẫn đến mâu thuẫn với $(1)$. Với $k = 2$, $30p + 15 \le T \le 30p + 16$; nếu $T < 6n + 4$ thì $T \le 30p + 13$, vô lí. Vậy $T = 30p + 16$: đúng 1 thí sinh (thí sinh $n$) làm 5 bài, $n - 1$ thí sinh làm 4 bài, có 1 cặp bài có $2p + 2$ người cùng giải và các cặp còn lại $2p + 1$. Xét ma trận $B$ bỏ cột $n$, tính số số 1 trên 6 hàng của $B$ (bằng tổng cặp chung chia 3) trong cả hai trường hợp đều dẫn đến điều vô lí về tính chia hết cho 3.

## II. Sử dụng ma trận để giải bài toán bằng quy nạp

### Bài toán 5 *(HMMT 2017)*
Trong phòng có $2017$ con ếch và $2017$ con cóc, mỗi con ếch là bạn của đúng 2 con cóc. Gọi $N$ là số cách ghép cặp mỗi con ếch với một con cóc là bạn sao cho mỗi con cóc ghép với không quá 1 con ếch. Gọi $D$ là tập các giá trị có thể của $N$. Tìm số phần tử và tổng các phần tử của $D$.

**Lời giải.** Xét bài toán tổng quát với $n$ ếch, $n$ cóc ($n > 1$) và ma trận vuông $A$ cấp $n$ có đúng 2 số 1 trên mỗi cột. Nếu $A$ có hàng toàn $0$ thì $N = 0$. Ngược lại, bằng quy nạp chứng minh $D_n = \{0;\; 2^k : 1 \le k \le n/2, k \in \mathbb{Z}\}$: chọn hàng $n$ có ít số 1 nhất (1 hoặc 2 số 1); nếu 1 số 1 thì rút về $S_n = S_{n-1}$, nếu 2 số 1 thì rút về $S_n = 2S_{n-2}$. Với $n = 2017$, $D_{2017} = \{0, 2, 4, \dots, 2^{1008}\}$.

### Bài toán 6 *(VMO 2015)*
Có $m$ nữ và $n$ nam ($m, n \ge 2$) tham gia liên hoan song ca (mỗi chương trình mỗi người hát ít nhất 1 bài, mỗi cặp hát tối đa 1 bài).
a) Chứng minh trong các chương trình lệ thuộc vào học sinh $X$, số chương trình có số lẻ bài hát bằng số chương trình có số chẵn bài hát.
b) Chứng minh có thể sắp xếp tất cả các chương trình sao cho hai buổi liên tiếp có số bài hát khác tính chẵn lẻ.

**Lời giải.** Biểu diễn mỗi chương trình bằng ma trận $m \times n$ gồm $0, 1$ có mỗi hàng, mỗi cột ít nhất một số 1.
a) Gọi $X$ là nam 1, $E$ là tập ma trận tương ứng các chương trình phụ thuộc $X$, $F$ là tập ma trận $m \times (n - 1)$ có ít nhất một hàng toàn $0$ (gọi có $k$ hàng toàn $0$, $1 \le k < m$). Từ một ma trận $B \in F$ có $a$ số 1, khi thêm cột 1 phải đặt số 1 ở cả $k$ hàng toàn $0$, còn lại chọn tùy ý trên $m - k$ hàng kia. Do $\sum_{j=0}^{m-k} (-1)^j C_{m-k}^j = 0$, số ma trận sinh ra có chẵn số 1 bằng số ma trận có lẻ số 1.
b) Chia thành $S_1$ (phụ thuộc nam 1) và $S_2$ (không phụ thuộc nam 1). Trong $S_1$ chẵn = lẻ; bằng quy nạp theo $n$ chứng minh trong $S_2$ số chương trình chẵn và lẻ hơn kém nhau đúng 1, từ đó sắp xếp xen kẽ được.

### Bài toán 7 *(VMO 2018)*
Với $n, d \in \mathbb{N}^*$, gọi $S_n(d)$ là tập các bộ $(x_1, \dots, x_d)$ thỏa mãn $x_i \in \{1, \dots, n\}$, $x_{i+1} \neq x_i$, và không tồn tại $1 \le i < j < k < l \le d$ sao cho $x_i = x_k$ và $x_j = x_l$.
a) Tìm $|S_3(5)|$.
b) Chứng minh $S_n(d) \neq \varnothing \Leftrightarrow d \le 2n - 1$.

**Lời giải.** Đồng nhất mỗi bộ với ma trận $A$ cỡ $d \times n$ ($a_{ij} = 1 \Leftrightarrow x_i = j$), tập $M_{d \times n}$.
a) Dễ đếm được $|S_3(5)| = 12$ (là 6 hoán vị cột của hai dạng ma trận tương ứng với $(1, 2, 1, 3, 1)$ và $(1, 2, 3, 2, 1)$).
b) Chỉ cần chứng minh $S_n(2n) = \varnothing$ bằng quy nạp theo $n$. Giả sử $A \in M_{(2n+2) \times (n+1)}$: nếu có cột chứa 2 số 1 (bỏ cột đó và 2 hàng) hoặc cột toàn 0 (bỏ cột đó) đều mâu thuẫn giả thiết quy nạp. Nếu mọi cột chỉ chứa 3 hoặc 1 số 1, gọi có $k$ cột chứa 3 số 1 thì bằng quy nạp phải có nhiều hơn $k$ cột chứa 1 số 1, dẫn đến $2k = n + 1 \ge 2k + 1$, vô lí.

## Bài tập đề nghị
1. *(IMC 2002)* Trong kì thi có 2000 thí sinh, 6 bài toán, mỗi bài có ít nhất 120 người giải được. Chứng minh có ít nhất 2 thí sinh sao cho mỗi bài toán được giải bởi ít nhất một trong hai người.
2. *(Olympic toàn Nga 1996)* Có 1600 ủy viên tham gia 16000 ủy ban, mỗi ủy ban đúng 80 người. Chứng minh tồn tại hai ủy ban có ít nhất 4 ủy viên chung.
3. Gọi $A_1, \dots, A_7 \subset \{1, \dots, 7\}$ với $|A_i| \ge 3$ và mọi $m, n \in A$ thuộc duy nhất một $A_i$. Chứng minh $|A_i \cap A_j| = 1, \forall i \neq j$.
4. *(Switzerland 2010)* Trong một ngôi làng có các hiệp hội; mỗi người thuộc ít nhất $k$ hiệp hội và hai hiệp hội bất kì có đúng 1 thành viên chung. Chứng minh có ít nhất $k$ hiệp hội cùng số thành viên.
5. *(Iran 2011)* Một trường có $n$ sinh viên và các lớp học (mỗi lớp $\ge 2$ người); nếu hai lớp có ít nhất 1 sinh viên chung thì số sinh viên hai lớp khác nhau. Chứng minh số lớp $\le (n - 1)^2$.
6. Cho $A_1, \dots, A_k \subset \{1, \dots, n\}$ sao cho $A_i \not\subset A_j$ ($\forall i \neq j$). Chứng minh $k \le C_n^{\lfloor n/2 \rfloor}$.
7. *(VMO 2003)* Gọi $s_n$ là số hoán vị $(a_1, \dots, a_n)$ của $\{1, \dots, n\}$ thỏa $1 \le |a_i - i| \le 2$. Chứng minh với $n > 6$: $1{,}75 s_{n-1} < s_n < 2 s_{n-1}$.
8. *(VMO 2016)* Trồng hai loại cây trên lưới $m \times n$ sao cho tổng số cây hai loại bằng nhau và chênh lệch trên mỗi hàng (cột) không nhỏ hơn nửa số ô hàng (cột) đó. a) Chỉ ra một cách trồng khi $m = n = 2016$; b) Chứng minh $4 \mid m$ và $4 \mid n$.
9. *(Hà Tĩnh 2017)* Một lớp 35 học sinh tổ chức 4 chuyến đi sao cho mỗi em đi ít nhất 1 chuyến và chuyến $k + 1$ có ít nhất 1 em từng đi chuyến $k$ ($k = 1, 2, 3$). Tìm số cách tổ chức.
