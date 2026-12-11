---
layout: thtt_article
title: "Bài toán về điểm Fermat và ứng dụng chứng minh nguyên lí thế năng cực tiểu"
slug: "06-bai-toan-ve-diem-fermat-va-ung-dung-chung-minh-nguyen-li-the-nang-cuc-tieu"
section: "Từ Kho tàng Toán học"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 366
month: "12"
year: 2007
magazine_pages: "8–11"
pages: "8–11"
lang: vi
permalink: /thtt/366/06-bai-toan-ve-diem-fermat-va-ung-dung-chung-minh-nguyen-li-the-nang-cuc-tieu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-kho-tang.webp' | relative_url }}" alt="Chuyên mục Từ Kho tàng Toán học">
</figure>

## I. Lời giải "sơ cấp" của bài toán về điểm Fermat của một hệ điểm

### 1.1. Mở đầu

Trong tạp chí "Toán học và Tuổi trẻ" số 359 có bài toán T12/359 về cực trị hình học không gian mà đáp án đã được giới thiệu trong số 363, tháng 9 năm 2007 mới đây.

Bài toán này là một trường hợp đặc biệt của bài toán tìm "điểm Fermat" hay "điểm cực tiểu" của một hệ điểm, kí hiệu là

$$\{A_i(p_i),\, i = 1, 2, \dots, n\} \qquad (1)$$

có gắn với các hệ số (mà ta gọi là "trọng số") dương $p_i$ ($i = 1, 2, \dots, n$) tương ứng cho trước, trong đó $n \ge 2$ là một số nguyên dương đã cho.

Trong lịch sử, nhà toán học Pháp nổi tiếng Pierre Fermat là người đầu tiên phát biểu bài toán cực trị hình học thú vị nói trên (vào thế kỉ XVII) nên bài toán được gọi ngắn gọn là "bài toán Fermat" (về điểm cực tiểu của một hệ điểm). Ít năm sau đó, người đầu tiên cho lời giải bài toán Fermat là nhà toán học Ý Torricelli trong trường hợp $n = 3$, $p_1 = p_2 = p_3 = 1$. Vì thế, điểm cực tiểu của hệ ba điểm là các đỉnh của một tam giác được gọi là "điểm Torricelli" trong hình tam giác. Từ đó đến nay, vào thời của Fermat cho đến thế kỉ XIX và gần đây, cuối thế kỉ XX cũng đã có một số bài báo ở trong và ngoài nước viết về bài toán Fermat – Torricelli.

### 1.2. Một số khái niệm và kiến thức toán học bổ trợ

Để trình bày vấn đề đặt ra được đầy đủ và gọn, trước hết tác giả bài viết cung cấp bổ sung cho bạn đọc một số khái niệm và kiến thức toán học bổ trợ mà ở một mức độ nào đó đôi chút có nằm ngoài chương trình SGK toán bậc THPT.

**1. Hình lồi.** Một hình phẳng hay một vật thể hình học (trong không gian) $\mathcal{H}$ được gọi là một *hình lồi* nếu hai điểm $A, B$ nào đó đã thuộc $\mathcal{H}$ thì mọi điểm $M$ của đoạn thẳng $AB$ cũng thuộc $\mathcal{H}$.

**2. Bao lồi.** Giả sử $A_1, A_2, \dots, A_n$ là $n$ điểm phân biệt đồng phẳng hay không đồng phẳng. *Hình lồi nhỏ nhất* trong mặt phẳng $(\mathcal{P})$ hay trong không gian $(\mathcal{K})$ chứa tất cả $n$ điểm $A_i$ ($i = 1, 2, \dots, n$) đó được gọi là *bao lồi tuyến tính* hay vắn tắt là *bao lồi của hệ điểm* $\{A_i\}$, hay *bao lồi sinh bởi hệ điểm* $\{A_i\}$ đó và kí hiệu là $\mathcal{B}\{A_1, A_2, \dots, A_n\}$, hoặc vắn tắt nữa là $\mathcal{B}$. Dễ thấy $\mathcal{B}\{A_1, A_2, \dots, A_n\}$ là một miền đa giác lồi hoặc một miền đa diện lồi tùy theo hệ điểm $\{A_i\}$ nằm trong $\mathcal{P}$ hay nằm trong $\mathcal{K}$. Ngoài ra số đỉnh (còn gọi là *điểm cực biên*) của $\mathcal{B}$ cũng là số điểm của hệ $\{A_i\}$, nhưng không nhiều hơn $n$, vì có thể có $m$ ($m < n$) điểm của hệ điểm $\{A_i\}$ trở thành điểm trong của bao lồi $\mathcal{B}$ của hệ đó.

**3. Góc khối.** Góc đa diện ba chiều, hay còn được gọi là *góc tam diện đặc khối* hay *góc đặc*. Khái niệm hình học mới này được xây dựng (định nghĩa) như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/diem-fermat-h1.svg' | relative_url }}" alt="Hình 1 — Góc khối trên mặt cầu">
  <figcaption>Hình 1</figcaption>
</figure>

Trên mặt cầu $\mathcal{C}$ bán kính tùy ý (Hình 1), hãy chọn một miền đóng $\mathcal{D}$ bất kì giới hạn bởi một đường cong cầu kín $\gamma$. Xét hợp của tất cả các tia có gốc chung ở tâm $O$ của $\mathcal{C}$ và đi qua các điểm của miền cầu đóng $\mathcal{D}$ giới hạn bởi $\gamma$. Hình không gian đặc (3 chiều) được tạo thành như vậy gọi là *góc khối* có đỉnh là $O$ và có giá là miền cầu đóng $\mathcal{D}$.

Góc tam diện ba chiều (hay góc tam diện đặc) nói riêng và góc khối nói chung là khái niệm tương tự trong không gian với khái niệm miền góc hai chiều trong mặt phẳng và do đó, chúng có thể đo được. Giả thiết rằng mặt cầu $\mathcal{C}$ là một mặt cầu đơn vị, tức có bán kính $R = 1$. Ta lấy *số đo diện tích miền cầu $\mathcal{D}$ trên mặt cầu đơn vị làm số đo góc khối*. Nếu diện tích $s(\mathcal{D})$ của miền cầu đó bằng đơn vị thì ta nói rằng số đo của góc khối tương ứng với miền $\mathcal{D}$ trên $\mathcal{C}$ bằng $1$ *(radian – góc khối)*. Vì số đo diện tích của toàn thể mặt cầu đơn vị $\mathcal{C}$ bằng $4\pi$ đơn vị nên số đo của góc khối toàn thể không gian xung quanh tâm $O$ của $\mathcal{C}$ bằng $4\pi$ radian – góc khối. Bởi vậy, hiển nhiên là số đo của góc khối không lớn hơn $4\pi$ radian – góc khối. Đối với bất cứ góc tam diện đặc nào, số đo $\delta$ góc khối của nó bằng $\delta = \alpha + \beta + \gamma - \pi$ (radian – góc khối), trong đó $\alpha, \beta$ và $\gamma$ là số đo các góc nhị diện của nó. Chẳng hạn, góc khối của góc tam diện vuông là

$$\delta = 3 \cdot \frac{\pi}{2} - \pi = \frac{\pi}{2} \quad (\text{radian – góc khối}),$$

đúng bằng $\dfrac{1}{8}$ số đo góc đặc của toàn bộ không gian ở xung quanh bất kì một điểm nào. Khái niệm góc khối thường gặp trong bộ môn vật lí, nhất là trong quang học khi gặp vấn đề liên quan đến sự truyền ánh sáng (nhất là phải đo cường độ sáng).

**4. Định lí về tồn tại cực tiểu của một hàm nhiều biến số thực của giải tích toán học.** Một hàm liên tục $f(M) = f(x, y, z)$ xác định với mọi điểm $M(x, y, z)$ trong không gian và luôn lấy giá trị dương, đồng thời $f(x, y, z) \to +\infty$ khi $x, y, z$ đều dẫn đến $+\infty$, thì nhất thiết phải có giá trị dương nhỏ nhất (Định lí Weierstrass).

### 1.3. Phát biểu bài toán về điểm Fermat của một hệ điểm

Trong mặt phẳng hay trong không gian $(\mathcal{K})$ (không gian 3 chiều thông thường, có thể mở rộng vào không gian Euclide $p$ chiều $\mathbb{R}_p$, $p > 3$) cho hệ điểm (1), trong đó $\{A_i\}$ là tập $n$ điểm phân biệt cho trước và $\{p_i\}$ là tập $n$ số dương cho trước gọi là những "trọng số" dương, gắn với các điểm $A_i$ tương ứng với cùng chỉ số $i = 1, 2, \dots, n$.

Tìm trong $(\mathcal{K})$ một điểm $M$ sao cho biểu thức

$$f = f(M) = \sum_{i=1}^n p_i MA_i, \qquad (p_i > 0 \text{ cho trước}) \qquad (2)$$

đạt giá trị nhỏ nhất và xác định giá trị cực tiểu $m = f(P)$ của hàm $f(M)$ đó đạt được ở điểm $M \equiv P$ tìm được (theo $p_i$ và $a_{ij} = A_i A_j = d(A_i, A_j)$; $i \ne j$, $\{i, j\} \subset \{1, 2, \dots, n\}$).

Ta gọi vị trí đặc trưng hình học $P$ của điểm $M$ thỏa mãn điều kiện hàm $f = f(M)$ đạt giá trị cực tiểu $m = f(P)$ ở điểm $P$ tìm được là "điểm Fermat" hay "điểm cực tiểu" của hệ điểm $\{A_i(p_i)\}$ gắn với $n$ trọng số dương $p_i$ ($i = 1, 2, \dots, n$) đã cho.

### 1.4. Các tính chất định tính đặc trưng hình học của điểm Fermat $P$

**Tính chất 1.** *Điểm Fermat $P$ của hệ điểm (1) là tồn tại và nói chung, là duy nhất.*

*Chứng minh.* a) *Tồn tại.* Thật vậy, giả sử hệ điểm (1) được xét trong không gian $E_p$ ($p = 2$, hoặc $p = 3$), chẳng hạn trong $(\mathcal{K})$ là $E_3$. Ta đưa vào trong $(\mathcal{K})$ một hệ tọa độ trực chuẩn Descartes vuông góc $Ox_1 x_2 x_3$. Trong hệ tọa độ này, điểm $A_i$ ($i = 1, 2, \dots, n$) có tọa độ $(a_1^i; a_2^i; a_3^i)$ và $(x_1; x_2; x_3)$ là các tọa độ của một điểm $M$ nào đó trong $(\mathcal{K})$. Khi đó

$$f(M) = f(x_1; x_2; x_3) = \sum_{i=1}^n p_i \sqrt{(x_1 - a_1^i)^2 + (x_2 - a_2^i)^2 + (x_3 - a_3^i)^2} \qquad (p_i > 0 \;\forall i). \qquad (3)$$

Vì $p_i > 0$ với mọi $i = 1, 2, \dots, n$ nên hàm liên tục ba biến thực (3) luôn lấy giá trị dương, xác định trên toàn không gian. Mặt khác, vì $M$ chạy khắp $(\mathcal{K})$ nên khi $M$ tiến ra vô tận thì $f(x_1, x_2, x_3) \to +\infty$. Bởi vậy, hàm liên tục ba biến thực (3) nhất thiết phải có giá trị dương nhỏ nhất và do đó hàm $f(M) = \sum p_i MA_i$ đạt cực tiểu $m = f(P)$ tại một điểm $P$ nào đó.

b) *Duy nhất.* Giả sử có hai điểm phân biệt $P_1$ và $P_2$ đều là "điểm cực tiểu" của hệ điểm (1) đã cho, nghĩa là

$$\sum_{i=1}^n p_i P_1 A_i = \sum_{i=1}^n p_i P_2 A_i = m = \min f(M).$$

Gọi $P$ là trung điểm của đoạn $P_1 P_2$, ta có $2PA_i \le P_1 A_i + P_2 A_i$ ($\forall i = 1, 2, \dots, n$). Suy ra

$$f(P) = \sum_{i=1}^n p_i PA_i \le \frac{1}{2}\sum_{i=1}^n p_i(P_1 A_i + P_2 A_i) = m. \qquad (4)$$

Đẳng thức xảy ra ở (4) khi và chỉ khi $A_i \in P_1 P_2$ với mọi $i = 1, 2, \dots, n$, nghĩa là khi và chỉ khi tất cả các điểm $A_i$ đều nằm trên đường thẳng $P_1 P_2$. Ta đi đến kết luận:
- "Điểm cực tiểu" $P$ của hệ điểm (1) là *tồn tại* và nói chung, là *duy nhất* nếu các điểm của hệ (1) không cùng nằm trên một đường thẳng.
- Nếu điểm cực tiểu của hệ điểm (1) *không duy nhất* thì nhất thiết các điểm của hệ đó phải thẳng hàng và khi đó dễ thấy rằng hệ điểm này có *vô số* "điểm cực tiểu". Chẳng hạn, với $n = 2$ và $p_1 = p_2 = p$, hàm $f(M)$ đạt cực tiểu $m = p \cdot A_1 A_2$ tại mọi điểm của đoạn $A_1 A_2$. $\square$

**Tính chất 2.** *Điểm Fermat $P$ của hệ điểm (1) không trùng với một $A_i$ nào của hệ đó khi và chỉ khi các "vectơ buộc" ở điểm $P$ cùng hướng với $\overrightarrow{PA_i}$ và có độ dài tỉ lệ với các trọng số dương $p_i$ tương ứng ở trạng thái cân bằng, nghĩa là $f(M) = \sum_{i=1}^n p_i MA_i$ đạt giá trị nhỏ nhất tại $P \notin \{A_1, A_2, \dots, A_n\}$ khi và chỉ khi*

$$\sum_{i=1}^n p_i \vec{e}_i = \vec{0}, \qquad (4)$$

*trong đó $\vec{e}_i = \dfrac{\overrightarrow{PA_i}}{PA_i}$ ($i = 1, 2, \dots, n$).*

*Chứng minh.* Với mọi điểm $M \in (\mathcal{K})$, sử dụng BĐT $|\vec{a}| \cdot |\vec{b}| \ge \vec{a} \cdot \vec{b}$, ta được

$$f(M) = \sum_{i=1}^n p_i MA_i = \sum_{i=1}^n \frac{p_i}{PA_i} MA_i \cdot PA_i \ge \sum_{i=1}^n \frac{p_i}{PA_i} \overrightarrow{MA_i} \cdot \overrightarrow{PA_i} = \sum_{i=1}^n \frac{p_i}{PA_i} (\overrightarrow{MP} + \overrightarrow{PA_i}) \cdot \overrightarrow{PA_i}.$$

Từ đó thu được

$$f(M) = \sum_{i=1}^n p_i MA_i \ge \sum_{i=1}^n p_i PA_i + \overrightarrow{MP} \cdot \left(\sum_{i=1}^n p_i \vec{e}_i\right),$$

hay

$$f(M) \ge f(P) + \overrightarrow{MP} \cdot \left(\sum_{i=1}^n p_i \vec{e}_i\right), \quad \forall M \in (\mathcal{K}). \qquad (5)$$

Vì $P \notin \{A_1, \dots, A_n\}$ là điểm Fermat nên $f(P) = m = \min f(M)$. Mặt khác, giá trị của tích vô hướng ở vế phải (5) với $\forall M \in (\mathcal{K})$ có thể dương, âm hay bằng $0$. Bởi vậy, từ (5) suy ra

$$f(M) \ge \min f(M) = m = f(P) \Leftrightarrow \overrightarrow{MP} \cdot \left(\sum_{i=1}^n p_i \vec{e}_i\right) = 0, \;\forall M \in (\mathcal{K}) \Leftrightarrow \sum_{i=1}^n p_i \vec{e}_i = \vec{0}. \quad \square$$

Từ đẳng thức vectơ (4) ta thu được các hệ quả sau đây:

**Hệ quả 1.** *Hàm vô hướng $f(M)$ có biểu thức (2) đạt được cực tiểu $f(P)$ ở một điểm $P \notin \{A_1, A_2, \dots, A_n\}$ chỉ khi mỗi số dương $p_k$ nhỏ hơn tổng các số còn lại, tức là khi $2p_k < \sum_{i=1}^n p_i$ ($k = 1, 2, \dots, n$).*

**Hệ quả 2.** *Nếu điểm Fermat $P$ của hệ điểm (1) không trùng với một điểm $A_i$ ($i = 1, 2, \dots, n$) nào của hệ điểm (1) thì $P$ là một điểm trong của bao lồi (tuyến tính) $\mathcal{B}$, xác định bởi các điểm $A_1, A_2, \dots, A_n$ của hệ điểm $\{A_i, i = 1, 2, \dots, n\}$ được xét.*

*Chứng minh.* Trên tia $PA_i$ ta lấy điểm $A'_i$ sao cho $\overrightarrow{PA'_i} = \lambda p_i \vec{e}_i$ và $PA'_i < PA_i$ với $i = 1, 2, \dots, n$ (6). Đối chiếu (4) và (6) ta suy ra $P$ là *trọng tâm* của hệ điểm $\{A'_1, A'_2, \dots, A'_n\}$ (1').

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/diem-fermat-h2.svg' | relative_url }}" alt="Hình 2 — Bao lồi B' nằm trong bao lồi B">
  <figcaption>Hình 2</figcaption>
</figure>

Bởi vậy, theo tính chất của trọng tâm của một hệ điểm thì $P$ phải là một *điểm trong* của bao lồi $\mathcal{B}'$ xác định bởi hệ điểm (1') vừa dựng (Hình 2). Mặt khác vì $A'_i \in [PA_i]$ ($i = 1, 2, \dots, n$) nên $\mathcal{B}' \subset \mathcal{B}$, bởi vậy $P$ phải là một điểm trong của bao lồi $\mathcal{B}\{A_1, A_2, \dots, A_n\}$ của hệ điểm (1). $\square$

**Hệ quả 3.** *Nếu điểm Fermat $P$ của hệ điểm (1) không là một điểm trong của bao lồi $\mathcal{B}$ của hệ điểm đó thì $P \in \{A_1, A_2, \dots, A_n\}$.*

*Chứng minh.* (Phản chứng). Theo giả thiết vừa nêu, $P$ không là một điểm trong nào của $\mathcal{B}$ thì nó chỉ có thể là một điểm biên trên mặt hoặc trên cạnh của hình lồi đặc $\mathcal{B}$. Lại giả sử $P \notin \{A_1, A_2, \dots, A_n\}$; nhưng điều này sẽ dẫn đến mâu thuẫn.

Thật vậy, không mất tổng quát, chẳng hạn có thể giả sử $[A_1 A_2]$ là một cạnh và miền $[\triangle A_1 A_2 A_3]$ là một mặt biên của $\mathcal{B}$ và giả sử $P$ là một điểm trong của $[\triangle A_1 A_2 A_3]$ hoặc của $[A_1 A_2]$. Đặt $\overrightarrow{PX} = \sum_{i=1}^3 p_i \vec{e}_i$ và $\overrightarrow{PY} = \sum_{j=4}^n p_j \vec{e}_j$, thế thì $\overrightarrow{PX} + \overrightarrow{PY} = \vec{0}$ (Tính chất 2). Theo cách dựng thì $\overrightarrow{PX}$ nằm trong mặt phẳng chứa mặt biên $[\triangle A_1 A_2 A_3]$ của $\mathcal{B}$ và $\overrightarrow{PY}$ hoàn toàn nằm trong nửa không gian chứa $\mathcal{B}$ có bờ là mặt phẳng $(A_1 A_2 A_3)$ nên $\overrightarrow{PX}$ và $\overrightarrow{PY}$ không thể trực đối với nhau được, mâu thuẫn với (4). Lập luận tương tự đối với trường hợp $P$ là một điểm trong của $[A_1 A_2]$. Mâu thuẫn đó chứng tỏ $P \in \{A_1, A_2, \dots, A_n\}$. $\square$

**Hệ quả 4.** *Nếu $P \notin \{A_1, A_2, \dots, A_n\}$ là điểm Fermat của hệ điểm (1) thì $P$ cũng vẫn là điểm Fermat của bất cứ một hệ điểm $\{B_i(p_i), i = 1, 2, \dots, n\}$ nào mà các điểm $B_i$ của hệ đó nằm trên các tia $PA_i$ tương ứng và gắn với cùng trọng số dương $p_i$ ($i = 1, 2, \dots, n$) nào đó trùng với chính điểm $P$ (xem là trường hợp giới hạn).*

Thật vậy, dễ thấy Hệ quả 4 được suy ra từ Tính chất 2 khi viết được $\vec{e}_i = \dfrac{\overrightarrow{PA_i}}{PA_i} = \dfrac{\overrightarrow{PB_i}}{PB_i}$.

**Tính chất 3.** *Điểm Fermat $P$ của hệ điểm (1) trùng với điểm $A_k$ của hệ đó ($k \in \{1, 2, \dots, n\}$) khi và chỉ khi*

$$p_k \ge \left|\sum_{i \ne k} p_i \vec{e}_{ki}\right|, \qquad (7)$$

*trong đó $\vec{e}_{ki} = \dfrac{\overrightarrow{A_k A_i}}{A_k A_i}$ là vectơ đơn vị cùng hướng với $\overrightarrow{A_k A_i}$ ($i \ne k$, $k \in \{1, 2, \dots, n\}$), đồng thời hàm $f(M)$ đạt giá trị nhỏ nhất*

$$m = f(A_k) = \sum_{i \ne k} p_i a_{ki}, \qquad (8)$$

*trong đó $a_{ki} = A_k A_i$ là khoảng cách từ $P \equiv A_k$ đến $A_i$ ($i \ne k$).*

*Chứng minh.* Với mọi điểm $M \in (\mathcal{K})$, sử dụng BĐT kép $|\vec{a}||\vec{b}| \ge \vec{a} \cdot \vec{b} \ge -|\vec{a}||\vec{b}|$, ta được

$$f(M) = \sum_{i=1}^n p_i MA_i = p_k MA_k + \sum_{i \ne k} p_i MA_i \cdot |\vec{e}_{ki}| \ge p_k MA_k + \sum_{i \ne k} p_i \overrightarrow{MA_i} \cdot \vec{e}_{ki}, \quad \forall M \in (\mathcal{K}). \qquad (9)$$

Sau khi thay $\overrightarrow{MA_i} = \overrightarrow{MA_k} + \overrightarrow{A_k A_i}$ và $\vec{e}_{ki} = \dfrac{\overrightarrow{A_k A_i}}{A_k A_i}$ vào vế phải của BĐT (9) ở trên thì được

$$f(M) = \sum_{i=1}^n p_i MA_i \ge \sum_{i \ne k} p_i a_{ki} + MA_k\left(p_k - \left|\sum_{i \ne k} p_i \vec{e}_{ki}\right|\right), \quad \forall M \in (\mathcal{K}),$$

hay là

$$f(M) \ge f(A_k) + MA_k\left(p_k - \left|\sum_{i \ne k} p_i \vec{e}_{ki}\right|\right), \quad \forall M \in (\mathcal{K}). \qquad (10)$$

Bất đẳng thức (10) chỉ ra rằng: Điểm $A_k$ của hệ điểm (1) là điểm Fermat của hệ đó và do đó, $f(P) = f(A_k)$ là giá trị cực tiểu của $f(M)$, xác định bởi hệ thức (8) khi và chỉ khi

$$p_k - \left|\sum_{i \ne k} p_i \vec{e}_{ki}\right| \ge 0 \Leftrightarrow p_k \ge \left|\sum_{i \ne k} p_i \vec{e}_{ki}\right|; \quad \text{đó là đpcm.} \quad \square$$

*(Kì sau đăng tiếp)*
