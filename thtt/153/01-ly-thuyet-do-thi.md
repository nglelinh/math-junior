---
layout: thtt_article
title: "Một số khái niệm và bài toán của lý thuyết đồ thị"
slug: "01-ly-thuyet-do-thi"
section: "Bước đầu tìm hiểu toán học hiện đại"
author: "Đỗ Bá Khang"
issue: 153
month: "1–2"
year: 1987
magazine_pages: "1–3"
lang: vi
permalink: /thtt/153/01-ly-thuyet-do-thi/
---

Lý thuyết đồ thị là một ngành toán học trẻ và đang phát triển mạnh cả về lý thuyết lẫn ứng dụng. Mời các bạn làm quen với thế giới kỳ diệu của bộ môn toán học đẹp đẽ này qua một số định nghĩa cơ sở và mấy bài toán cụ thể.

## 1. Một số định nghĩa cơ sở

**Định nghĩa 1.** *Đồ thị* là một tập hợp gồm hữu hạn điểm gọi là *đỉnh* và một số đường nối một số cặp đỉnh gọi là *cạnh*.

Thường ta ký hiệu các đỉnh của đồ thị là $A_1, A_2, \dots, A_n$ còn các cạnh là $u_1, u_2, \dots, u_k$, mỗi cạnh $u$ sẽ nối $2$ đỉnh $A_i$ và $A_j$ nào đấy và ký hiệu là $u = A_iA_j$.

Hình 1 cho ta một số ví dụ về đồ thị.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Các ví dụ về đồ thị a, b, c">
  <figcaption>Hình 1</figcaption>
</figure>

Nếu $A_i \equiv A_j$, tức là nếu cạnh $u$ nối một đỉnh của đồ thị với chính nó thì gọi là *khuyên*. Nếu $2$ hay nhiều cạnh cùng nối $1$ cặp điểm ta gọi chúng là *cạnh kép*. Đồ thị không có khuyên và cạnh kép được gọi là *đồ thị đơn*. Ví dụ Hình 1a không phải là đồ thị đơn, còn Hình 1b và 1c là đồ thị đơn. Sau đây chúng ta chỉ xét các đồ thị đơn.

**Định nghĩa 2.** Số cạnh nối vào một đỉnh $A$ của đồ thị gọi là *bậc* của đỉnh $A$ và ký hiệu là $d(A)$.

**Định nghĩa 3.** Một dãy các đỉnh $A_1, A_2, \dots, A_m$ của đồ thị đơn được gọi là một *đường đi* của đồ thị nếu:

- a) $A_iA_{i+1}$ là cạnh của đồ thị với $1 \le i \le m - 1$;
- b) $A_i \ne A_j$ nếu $i \ne j$.

*Độ dài* của đường đi là số cạnh có trong đường đi. Như vậy, độ dài của đường đi $A_1, A_2, \dots, A_m$ là bằng $m - 1$.

Đặc biệt nếu $A_mA_1$ lại là một cạnh của đồ thị thì ta có một *chu trình* độ dài $m$.

**Định nghĩa 4.** Đồ thị gọi là *liên thông* nếu $2$ đỉnh bất kỳ đều có thể nối với nhau bởi một đường đi. Ví dụ đồ thị H.1b không liên thông còn đồ thị H.1a liên thông.

Dễ dàng nhận thấy rằng mỗi đồ thị không liên thông đều được chia thành một số đồ thị con liên thông, rời nhau, mỗi đồ thị con đó được gọi là *thành phần liên thông*. Ví dụ đồ thị H.1b có $2$ thành phần liên thông.

## 2. Một số bài toán được đưa về dạng đồ thị

**Bài toán 1.** Trong phòng có $n$ người ($n \ge 2$). Chứng minh rằng số người có một số lẻ người quen là số chẵn.

Chú ý rằng ta coi quan hệ quen nhau là đối xứng: nếu $A$ quen $B$ thì $B$ quen $A$.

Để đưa bài toán về dạng đồ thị, ta coi mỗi người là $1$ đỉnh của đồ thị và $2$ người quen nhau là $2$ đỉnh được nối bởi $1$ cạnh. Ta có bài toán đồ thị sau:

**Bài toán 1'.** Chứng minh rằng trong một đồ thị đơn $n$ đỉnh ($n \ge 2$), số đỉnh bậc lẻ là một số chẵn.

*Giải.* Ta đếm số cạnh của đồ thị bằng cách lấy tổng số cạnh đi vào mỗi đỉnh, tức là tổng của bậc các đỉnh. Vì mỗi một cạnh được đếm $2$ lần ở $2$ đầu nên số cạnh bằng $\frac{d(A_1) + d(A_2) + \dots + d(A_n)}{2}$. Nhưng số cạnh là số nguyên nên $d(A_1) + d(A_2) + \dots + d(A_n)$ chẵn và, do đó số đỉnh có bậc lẻ phải là số chẵn.

---

**Bài toán 2.** Trong phòng có $n$ người ($n \ge 3$). Biết rằng mỗi người quen với ít nhất $2$ người khác. Chứng minh rằng có thể chọn ra một số người để xếp ngồi quanh một bàn tròn sao cho mỗi người đều ngồi giữa $2$ người quen.

Bằng cách xây dựng đồ thị tương tự như ở bài toán 1, ta có bài toán đồ thị sau đây:

**Bài toán 2'.** Chứng minh rằng trong một đồ thị đơn $n$ đỉnh ($n \ge 3$), nếu bậc mỗi đỉnh đều $\ge 2$ thì tồn tại một chu trình.

*Giải.* Xét tất cả các đường đi có thể có trong đồ thị. Vì số đường đi là hữu hạn nên ta có thể chọn ra đường đi có độ dài lớn nhất, gọi đó là $A_1A_2\dots A_k$. Vì bậc của $A_1 \ge 2$ nên ngoài $A_2$ ra, $A_1$ còn phải được nối với ít nhất một đỉnh $B$ nào đó bởi một cạnh của đồ thị. Giả sử $B \ne A_i$ ($i = 3, 4, \dots, k$), khi đó vì $B \ne A_1,\; B \ne A_2$ nên ta có đường đi $BA_1A_2\dots A_k$ có độ dài lớn hơn, trái với cách chọn đường đi $A_1A_2\dots A_k$. Vậy $B = A_i$ với $i$ nào đó $3 \le i \le k$. Khi đó ta có chu trình $A_1A_2\dots A_{i-1}BA_1$.

---

**Bài toán 3.** Một lớp học có $2n$ học sinh đi nghỉ hè. Biết rằng mỗi em có ít nhất $n$ địa chỉ của các bạn và giả sử rằng nếu $A$ có địa chỉ của $B$ thì $B$ có địa chỉ của $A$. Chứng minh rằng các em học sinh có thể báo tin chuyền cho nhau.

Ở đây ta lại ký hiệu mỗi bạn học sinh bởi $1$ đỉnh, $2$ bạn có địa chỉ của nhau thì $2$ đỉnh tương ứng được nối bởi $1$ cạnh. Khi đó $2$ bạn có thể nhắn tin cho nhau nếu tồn tại một đường đi nối $2$ đỉnh tương ứng. Vậy ta có bài toán đồ thị sau:

**Bài toán 3'.** Một đồ thị đơn $2n$ đỉnh, mỗi đỉnh có bậc lớn hơn hoặc bằng $n$ là đồ thị liên thông.

*Giải.* Giả sử đồ thị không liên thông, khi đó trong số các thành phần liên thông của đồ thị có ít nhất $1$ thành phần chứa không quá $n$ đỉnh. Vì mỗi đỉnh của thành phần này chỉ được nối với các đỉnh của thành phần đó (các thành phần liên thông rời nhau) nên bậc của các đỉnh đó $\le n - 1$, trái với giả thiết. Vậy đồ thị phải liên thông.

---

**Bài toán 4.** Trong một buổi dạ hội mỗi người tham dự đều có ít nhất là $3$ người quen. Chứng minh rằng có thể chọn ra một số chẵn người để xếp ngồi quanh một bàn tròn sao cho mỗi người đều ngồi giữa hai người quen.

Bài toán đồ thị tương ứng là như sau:

**Bài toán 4'.** Chứng minh rằng nếu một đồ thị đơn có bậc mỗi đỉnh đều $\ge 3$ thì tồn tại chu trình có độ dài chẵn.

*Giải.* Giả sử tất cả các chu trình của đồ thị đều có độ dài lẻ. Xét tất cả các đường đi có trong đồ thị. Vì số đường đi là hữu hạn nên ta có thể chọn ra đường đi có độ dài lớn nhất, giả sử đó là $A_1A_2\dots A_k$. Vì $d(A_1) \ge 3$ nên ngoài $A_2$ ra, $A_1$ còn được nối bởi cạnh đồ thị với ít nhất $2$ đỉnh khác. Cũng như trong lời giải ví dụ 2, cả $2$ đỉnh này đều phải trong số các đỉnh từ $A_3$ đến $A_k$, giả sử đó là các đỉnh $A_i$ và $A_j$ ($i < j$). Vì chu trình $A_1A_2\dots A_iA_1$ và $A_1A_2\dots A_jA_1$ đều có độ dài lẻ nên $i$ và $j$ là số lẻ. Nhưng khi đó chu trình $A_1A_iA_{i+1}\dots A_jA_1$ có độ dài $j - i + 2$ là số chẵn (trong bản in ghi $j - i$). Mâu thuẫn chứng tỏ phải có chu trình có độ dài chẵn.

---

**Bài toán 5.** $n$ kỵ sỹ được nhà vua mời đến dự tiệc. Biết rằng cứ $2$ người không quen nhau thì có tổng số người quen $\ge n$. Chứng minh rằng có thể xếp cả $n$ kỵ sỹ quanh một bàn tròn để cho mỗi người đều ngồi giữa $2$ người mình quen.

Bài toán có thể phát biểu dưới dạng đồ thị như sau:

**Bài toán 5'.** Cho $1$ đồ thị đơn $n$ đỉnh ($n \ge 3$). Biết rằng cứ $2$ đỉnh không kề nhau thì có tổng số bậc $\ge n$. Chứng minh rằng tồn tại một chu trình đi qua tất cả các đỉnh (một chu trình như thế được gọi là *chu trình Hamintơn*).

Sau đây là tóm tắt cách giải của bài toán này:

Trước hết, tương tự như ở bài toán 3' ta chứng minh đồ thị là liên thông. Sau đó xét đường đi $A_1A_2\dots A_k$ có độ dài lớn nhất. Có $2$ trường hợp:

- **a)** Nếu $A_1$ kề với $A_k$ thì chu trình $A_1A_2\dots A_kA_1$ là chu trình Hamintơn. Thật vậy, nếu $k < n$ thì do tính liên thông ta tìm được một cạnh $A_iB$ với $B$ không nằm trong số các đỉnh $A_1, A_2, \dots, A_k$. Khi đó ta tìm được đường đi dài hơn $BA_iA_{i+1}\dots A_kA_1A_2\dots A_{i-1}$, trái với cách chọn $A_1A_2\dots A_k$ là đường đi dài nhất.
- **b)** Giả sử $A_1$ và $A_k$ không kề nhau, theo giả thiết ta có $d(A_1) + d(A_k) \ge n$. Khi đó ta có thể chứng minh rằng tồn tại $2$ đỉnh kề nhau $A_i, A_{i+1}$ ($1 < i < k - 1$) sao cho $A_1A_{i+1}$ và $A_iA_k$ là $2$ cạnh của đồ thị. Khi đó ta có đường đi $A_{i+1}A_{i+2}\dots A_kA_iA_{i-1}A_{i-2}\dots A_1$ cũng có độ dài $k$ mà lại có $2$ đầu mút là $A_{i+1}$ và $A_1$ kề nhau. Lập luận như ở phần a) suy ra khi đó $A_{i+1}A_{i+2}\dots A_kA_iA_{i-1}\dots A_1A_{i+1}$ là chu trình Hamintơn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-01-h2.svg' | relative_url }}" alt="Đường đi dài nhất A1 A2 ... Ai Ai+1 ... Ak">
  <figcaption>Đường đi dài nhất $A_1A_2\dots A_iA_{i+1}\dots A_k$</figcaption>
</figure>

Bước đầu làm quen với một số khái niệm và bài toán của lý thuyết đồ thị, bạn đọc đã biết thêm một công cụ mới để giải một số bài toán khó mà trước đây chỉ có thể giải bằng các lập luận lôgic dài dòng.

## Bài tập tự luyện

Để kết thúc, xin giới thiệu một số bài toán để bạn đọc tự luyện:

1. Một nước có $n$ tỉnh, giữa các tỉnh có hơn $\frac{(n-1)(n-2)}{2}$ đường bay hành khách. Chứng minh rằng một người có thể đi từ một tỉnh bất kỳ này đến một tỉnh bất kỳ khác chỉ bằng máy bay.
2. Trong bài 1, nếu số đường bay $\ge 2 + \frac{(n-1)(n-2)}{2}$, chứng minh rằng khi đó một người có thể xuất phát từ $1$ tỉnh bằng máy bay lần lượt bay đi tất cả các tỉnh, mỗi tỉnh đúng $1$ lần rồi lại trở về tỉnh xuất phát.
3. Trong phòng có $n$ người, mỗi người quen với ít nhất $k$ người khác. Chứng minh rằng có thể chọn ra ít nhất $k + 1$ người để xếp ngồi quanh một bàn tròn sao cho mỗi người đều ngồi giữa $2$ người quen.
4. Trên bàn cờ $4 \times 4$ ô vuông, chứng minh rằng con mã không thể đi qua tất cả các ô, mỗi ô đúng $1$ lần rồi lại trở về ô ban đầu.
