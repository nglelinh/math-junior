---
layout: thtt_article
title: "Phân hoạch tam giác của một đa giác"
slug: "08-phan-hoach-tam-giac-cua-mot-da-giac"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Văn Mậu"
issue: 208
month: "10"
year: 1994
magazine_pages: "15, Bìa 3"
pages: "15, Bìa 3"
lang: vi
permalink: /thtt/208/08-phan-hoach-tam-giac-cua-mot-da-giac/
---

Bên cạnh các bài toán hình học cổ điển, hình học tổ hợp nghiên cứu nhiều bài toán ghép hình và chia hình dựa trên những lập luận tổ hợp sắc bén (nguyên lí Diricle, đếm góc, bất biến, …). Bài viết này giới thiệu một số tính chất cơ bản của **phân hoạch tam giác** một đa giác lồi phẳng $K$ theo một hệ thống điểm cho trước.

Kí hiệu $\overset{\circ}{K}$ là tập hợp các điểm trong của đa giác $K$; ta viết $M \in K$ nếu $M \in \overset{\circ}{K}$ hoặc $M$ là điểm biên của $K$. Quy ước ba điểm thẳng hàng không tạo thành một tam giác (để tránh tam giác suy biến).

---

### Ví dụ 1 và Định nghĩa phân hoạch tam giác

**Ví dụ 1:** Cho tứ giác lồi $ABCD$ và một điểm trong $M$ của tứ giác. Có ba khả năng vị trí của $M$:

- **i)** $M$ không nằm trên hai đường chéo $AC$ và $BD$;
- **ii)** $M$ nằm trên $AC$ và ngoài $BD$ (hoặc ngược lại);
- **iii)** $M$ là giao điểm của $AC$ và $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-12-phan-hoach-vd1-3th.svg' | relative_url }}" alt="Ba khả năng vị trí của điểm M trong tứ giác ABCD">
  <figcaption>Ba trường hợp vị trí của điểm $M$ trong tứ giác $ABCD$</figcaption>
</figure>

Trường hợp i) tạo $4$ tam giác; trường hợp ii) có $4$ tam giác và $1$ "tam giác suy biến" ($BMD$); trường hợp iii) có $4$ tam giác và $2$ "tam giác suy biến" ($AMC, BMD$). Như vậy trong cả ba trường hợp đều thu được đúng $4$ tam giác phân biệt.

**Định nghĩa 1:** Cho đa giác phẳng lồi $K$ và $k$ điểm $M_j \in K$ ($j = 1, 2, \dots, k$). Ta nói $K$ được *phân hoạch tam giác* theo bộ điểm $\{M_1, M_2, \dots, M_k\}$ nếu $K$ được chia thành các tam giác thỏa mãn đồng thời bốn điều kiện:

1. Mỗi đỉnh của tam giác là một trong các điểm đã cho hoặc là đỉnh của $K$;
2. Mọi đỉnh của đa giác và mọi điểm đã cho đều là đỉnh của ít nhất một tam giác;
3. Không có đỉnh nào của một tam giác là điểm trong của cạnh một tam giác khác;
4. Các tam giác đôi một rời nhau về phần trong (phần trong của chúng không có điểm chung).

Điều kiện 3 loại trừ các tam giác suy biến khỏi phân hoạch. Với cùng một bộ điểm, có thể tồn tại nhiều cách phân hoạch khác nhau: chẳng hạn ở Ví dụ 1, trường hợp i) có $3$ cách phân hoạch như hình dưới đây (còn trường hợp ii) và iii) lần lượt có $2$ và $1$ cách).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-13-phan-hoach-vd1-cach.svg' | relative_url }}" alt="Ba cách phân hoạch tam giác cho trường hợp i của Ví dụ 1">
  <figcaption>Ba cách phân hoạch tam giác cho trường hợp i) ở Ví dụ 1</figcaption>
</figure>

**Ví dụ 2:** Với ngũ giác lồi $ABCDE$ (bộ điểm trong rỗng), có $5$ cách phân hoạch tam giác ứng với việc kẻ hai đường chéo xuất phát từ một trong năm đỉnh $A, B, C, D, E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-14-phan-hoach-ngu-giac.svg' | relative_url }}" alt="Minh họa các cách phân hoạch ngũ giác lồi ABCDE">
  <figcaption>Minh họa các cách phân hoạch tam giác ngũ giác lồi $ABCDE$</figcaption>
</figure>

Nhận xét quan trọng: dù cách phân hoạch khác nhau, **số lượng tam giác** trong mọi phân hoạch đều bất biến ($4$ tam giác ở Ví dụ 1; $3$ tam giác ở Ví dụ 2).

---

### Các bài toán đếm và cực trị

#### Bài toán 1
**Đề bài:** Cho $n$-giác lồi $K$ ($n \ge 3$). Chứng minh rằng số tam giác trong mỗi phân hoạch tam giác của $K$ (không có điểm trong) đều bằng $n - 2$.

**Giải:** Tổng các góc trong của $n$-giác $K$ bằng $(n - 2) \cdot 180^\circ$. Nếu một phân hoạch gồm $k$ tam giác thì tổng các góc trong của $k$ tam giác đó bằng $k \cdot 180^\circ$. Suy ra:

$$k \cdot 180^\circ = (n - 2) \cdot 180^\circ \implies k = n - 2.$$

#### Bài toán 2
**Đề bài:** Cho tam giác $K$ và $m$ điểm phân biệt nằm trong $K$. Chứng minh rằng mọi phân hoạch tam giác của $K$ theo $m$ điểm đó đều có $s = 2m + 1$ tam giác.

**Giải:** Nếu phân hoạch gồm $s$ tam giác thì tổng tất cả các góc trong của $s$ tam giác bằng $s \cdot 180^\circ$. Mặt khác, tổng góc tại $3$ đỉnh của tam giác $K$ là $180^\circ$, và tổng góc xung quanh mỗi điểm trong là $360^\circ$. Do đó:

$$s \cdot 180^\circ = 180^\circ + m \cdot 360^\circ \implies s = 2m + 1.$$

Tương tự, với $n$-giác lồi $K$ và $m$ điểm nằm trong $K$, số tam giác trong mỗi phân hoạch của $K$ theo $m$ điểm đó là:

$$s = n - 2 + 2m \qquad (1).$$

*(Sự tồn tại của ít nhất một phân hoạch tam giác dành cho bạn đọc tự chứng minh.)*

**Hệ quả:** Gọi mỗi cạnh của tam giác trong phân hoạch không trùng với cạnh của $n$-giác $K$ là một *cạnh trong*. Số cạnh trong của mọi phân hoạch $n$-giác $K$ theo $m$ điểm trong là một hằng số bằng $n - 3 + 3m$ *(lưu ý: trong bản in gốc ghi nhầm công thức là $2m - 2$; thực tế theo đếm bậc cạnh $3s = n + 2e_{\text{trong}} \implies e_{\text{trong}} = \dfrac{3(n - 2 + 2m) - n}{2} = n - 3 + 3m$, khi $n = 3$ là $3m$)*.

#### Bài toán 3
**Đề bài:** Chứng minh rằng với $49$ điểm tùy ý trong hình vuông cạnh bằng $1$, trong mỗi phân hoạch hình vuông theo $49$ điểm đó, luôn tồn tại ít nhất một tam giác có diện tích $\le \dfrac{1}{100}$.

**Giải:** Theo công thức $(1)$ với $n = 4$ và $m = 49$, số tam giác trong mọi phân hoạch bằng:

$$s = 4 - 2 + 2 \cdot 49 = 100.$$

Vì tổng diện tích của $100$ tam giác này bằng diện tích hình vuông là $1$, theo nguyên lí Diricle tồn tại ít nhất một tam giác có diện tích $\le \dfrac{1}{100}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-15-phan-hoach-hinh-vuong-49.svg' | relative_url }}" alt="Phân hoạch hình vuông theo 49 điểm chia đường chéo AC thành 50 đoạn bằng nhau">
  <figcaption>Minh họa $49$ điểm chia đường chéo $AC$ thành $50$ phần bằng nhau — mọi tam giác đều có diện tích $\frac{1}{100}$</figcaption>
</figure>

**Nhận xét:** Số $49$ là số nhỏ nhất để kết luận đúng. Thật vậy, lấy $49$ điểm $A_1, A_2, \dots, A_{49}$ chia đường chéo $AC$ thành $50$ đoạn bằng nhau ($A_0 = A, A_{50} = C$) thì mọi tam giác $B A_i A_{i+1}$ và $D A_i A_{i+1}$ ($i = 0, 1, \dots, 49$) đều có diện tích đúng bằng $\dfrac{1}{100}$. Lưu ý thêm rằng nếu bỏ điều kiện 3 trong Định nghĩa 1 (cho phép tam giác suy biến), việc đánh giá tương tự Bài toán 3 sẽ trở nên phức tạp hơn nhiều.

#### Bài toán 4
**Đề bài:** Cho hình vuông $ABCD$ có diện tích bằng $1$. Hãy xác định số dương $a$ nhỏ nhất sao cho với mọi điểm $M$ trong hình vuông đều tìm được ít nhất một tam giác có một đỉnh là $M$ và hai đỉnh kia là đỉnh của hình vuông $ABCD$ với diện tích $\le a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-16-phan-hoach-bt4.svg' | relative_url }}" alt="Hình vuông đơn vị ABCD với tâm E, trung điểm F của AD và điểm M là trung điểm EF">
  <figcaption>Minh họa Bài toán 4 với hệ trục tọa độ đặt tại $A(0, 0)$ trong hình vuông đơn vị $ABCD$</figcaption>
</figure>

**Giải:** Gọi $E$ là tâm hình vuông và $F$ là trung điểm cạnh $AD$. Do tính đối xứng qua tâm $E$, chỉ cần xét $M \in \triangle EAD$; do tính đối xứng qua trục $EF$, chỉ cần xét $M$ nằm trên đoạn $EF$.

Chọn $M$ trên $EF$ sao cho $S_{MBD} = S_{MAD}$, ta thu được $M$ là trung điểm của $EF$. Khi đó $a = S_{MAD} = \dfrac{1}{8}$ (có thể kiểm tra trực tiếp bằng cách đặt hệ trục tọa độ $A(0, 0), B(0, 1), C(1, 1), D(1, 0)$).

Giá trị $a = \dfrac{1}{8}$ vẫn giữ nguyên cho trường hợp có hai điểm trong hình vuông. Tuy nhiên, khi số điểm là $3, 4$ hoặc $5$ (hoặc thay $4$ đỉnh hình vuông bằng $4$ điểm cố định tùy ý trong hình vuông), các tính toán sẽ phức tạp hơn rất nhiều.
