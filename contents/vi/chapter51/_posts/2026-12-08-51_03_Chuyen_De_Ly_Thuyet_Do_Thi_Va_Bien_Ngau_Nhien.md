---
layout: post
title: "Chuyên đề: Giới thiệu lí thuyết đồ thị và thuật toán đường đi"
chapter: '51'
order: 3
lang: vi
categories:
- chapter51
lesson_type: optional
excerpt: "Chuyên đề học tập Toán 11 (GDPT 2018): khái niệm đồ thị, bậc của đỉnh, đường đi Euler, đường đi Hamilton và ứng dụng."
---

Một mạng lưới giao thông, bản đồ đường bay hay sơ đồ kết bạn trên mạng xã hội đều có thể thu gọn thành các **đỉnh** nối với nhau bằng các **cạnh** — đó là đối tượng nghiên cứu của **Lí thuyết đồ thị** (một chuyên đề học tập rất thú vị của Toán 11 mới, nối thẳng sang Tin học và khoá Toán rời rạc!).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài chuyên đề này, học sinh có thể:

- nhận biết **đồ thị vô hướng**, đỉnh, cạnh và **bậc của đỉnh** ($\deg(v)$);
- vận dụng **bổ đề bắt tay** ($\sum \deg(v) = 2\lvert E \rvert$) để kiểm tra tính khả thi của một cấu trúc mạng;
- phân biệt **đường đi / chu trình Euler** (đi qua mỗi *cạnh* đúng $1$ lần) với **đường đi / chu trình Hamilton** (đi qua mỗi *đỉnh* đúng $1$ lần) và áp dụng điều kiện tồn tại Euler.

</div>

## Bài toán mở đầu

Vào thế kỉ XVIII, thành phố Königsberg (nay thuộc Nga) có hai hòn đảo lớn nằm giữa sông Pregel, được nối với hai bên bờ và nối với nhau bằng tất cả **$7$ cây cầu**. Người dân thành phố thường đố nhau một thử thách cuối tuần: *"Liệu có thể đi dạo xuất phát từ một điểm bất kì, đi qua tất cả $7$ cây cầu mỗi cầu đúng một lần rồi quay về nơi xuất phát hay không?"*

Nhiều người đã đi thử hàng chục lộ trình khác nhau nhưng đều thất bại ở cây cầu cuối cùng. Năm $1736$, nhà toán học vĩ đại **Leonhard Euler** chỉ cần vẽ một sơ đồ gồm $4$ dấu chấm và $7$ nét nối rồi chứng minh chỉ trong vài dòng rằng chuyến đi dạo đó là **bất khả thi**.

**Câu hỏi:** Euler đã biến bản đồ thành phố rắc rối thành mô hình toán học đơn giản nào, và đặc điểm nào của $4$ vùng đất đã "khóa chặt" khả năng đi qua mỗi cây cầu đúng $1$ lần?

## Trực giác và Khám phá

Để nhìn thấu bài toán của Euler, ta hãy gạt bỏ hình dáng uốn lượn của con sông hay kích thước của các hòn đảo: mỗi vùng đất chỉ cần biểu diễn bằng $1$ **đỉnh** (dấu chấm), và mỗi cây cầu là $1$ **cạnh** (nét nối hai đỉnh).

Bây giờ hãy nghĩ về điều xảy ra tại một đỉnh trung gian trên hành trình đi qua mọi cạnh:
- Mỗi lần bạn **đi vào** một vùng đất qua $1$ cây cầu rồi lại **đi ra** khỏi vùng đất đó qua $1$ cây cầu khác, bạn đã sử dụng mất **$2$ cây cầu** nối với vùng đất ấy.
- Do đó, mọi vùng đất *không phải điểm đầu hay điểm cuối* bắt buộc phải có số cây cầu nối tới nó là **một số chẵn** ($2, 4, 6\ldots$)!
- Chỉ riêng **điểm xuất phát** và **điểm kết thúc** (nếu khác nhau) mới được phép có **số cầu lẻ** (một đầu để bước ra, một đầu để bước vào kết thúc).

Như vậy, một lộ trình đi qua mọi cạnh đúng $1$ lần chỉ có thể tồn tại khi có **tối đa $2$ đỉnh bậc lẻ** (tức $0$ hoặc $2$ đỉnh bậc lẻ). Ở Königsberg, cả $4$ vùng đất đều nối với $3, 3, 3$ và $5$ cây cầu — cả $4$ đỉnh đều có bậc lẻ! Không có cách nào thoát khỏi sự tắc nghẽn tại ít nhất $2$ vùng đất.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đồ thị, bậc của đỉnh và đồ thị liên thông).**
- Một **đồ thị vô hướng** $G = (V, E)$ gồm tập hữu hạn khác rỗng các **đỉnh** $V$ và tập các **cạnh** $E$ (mỗi cạnh nối hai đỉnh nào đó của $V$).
- **Bậc của đỉnh $v$**, kí hiệu $\deg(v)$ (hoặc $d(v)$), là số cạnh liên thuộc với đỉnh $v$ (mỗi khuyên tại $v$, nếu có, tính là $2$ bậc). Đỉnh có bậc chẵn gọi là **đỉnh bậc chẵn**, đỉnh có bậc lẻ gọi là **đỉnh bậc lẻ**.
- Đồ thị gọi là **liên thông** nếu giữa hai đỉnh bất kì luôn có một đường đi nối chúng.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Định lí bắt tay).** Trong mọi đồ thị vô hướng $G = (V, E)$, tổng bậc của tất cả các đỉnh luôn bằng **hai lần số cạnh**:
$$\sum_{v \in V} \deg(v) = 2\lvert E \rvert.$$
**Hệ quả:** Trong mọi đồ thị, **số đỉnh bậc lẻ luôn là một số chẵn**.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 và Định lí 2 (Đường đi và chu trình Euler).**
- **Đường đi Euler** là đường đi đi qua **mỗi cạnh** của đồ thị đúng $1$ lần. Nếu đường đi đó khép kín (điểm đầu trùng điểm cuối), nó gọi là **chu trình Euler**.
- **Định lí Euler:** Một đồ thị liên thông $G$:
  - có **chu trình Euler** $\iff$ mọi đỉnh của $G$ đều có **bậc chẵn** ($0$ đỉnh bậc lẻ);
  - có **đường đi Euler** (không là chu trình) $\iff$ $G$ có **đúng $2$ đỉnh bậc lẻ** (và đường đi phải bắt đầu từ một đỉnh bậc lẻ, kết thúc ở đỉnh bậc lẻ còn lại).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Đường đi và chu trình Hamilton).**
- **Đường đi Hamilton** là đường đi qua **mỗi đỉnh** của đồ thị đúng $1$ lần.
- **Chu trình Hamilton** là chu trình đi qua **mỗi đỉnh** đúng $1$ lần (ngoại trừ đỉnh xuất phát trùng với đỉnh kết thúc).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm Euler (theo CẠNH) với Hamilton (theo ĐỈNH):**
   - **Euler** quan tâm đi hết mọi **cạnh** mỗi cạnh $1$ lần (điều kiện kiểm tra cực nhanh bằng *bậc đỉnh*).
   - **Hamilton** quan tâm ghé thăm mọi **đỉnh** mỗi đỉnh $1$ lần (không có tiêu chuẩn bậc đơn giản như Euler, thường gắn với bài toán người giao hàng).
2. **Quên kiểm tra tính liên thông:** Định lí Euler chỉ áp dụng cho **đồ thị liên thông** (không bị chia cắt thành hai mảnh rời nhau không có cạnh nối).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải quyết Bài toán mở đầu — 7 cây cầu Königsberg).** Thành phố Königsberg có $4$ vùng đất $A, B, C, D$ nối bởi $7$ cây cầu. Khi mô hình hóa thành đồ thị $4$ đỉnh, bậc của các đỉnh lần lượt là $\deg(A) = 5$, $\deg(B) = 3$, $\deg(C) = 3$, $\deg(D) = 3$.
- Kiểm tra định lí bắt tay: $\sum \deg(v) = 5 + 3 + 3 + 3 = 14 = 2 \cdot 7$ (khớp đúng $7$ cây cầu).
- Số đỉnh bậc lẻ là **$4$** (lớn hơn $2$).
- Theo Định lí Euler, đồ thị **không có chu trình Euler** và cũng **không có đường đi Euler**, nên không thể đi qua tất cả $7$ cây cầu mỗi cầu đúng $1$ lần.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra đường đi Euler và chu trình Euler).** Một đồ thị liên thông có $6$ đỉnh với bậc các đỉnh lần lượt là $2, 2, 3, 3, 4, 4$.
a) Tính số cạnh của đồ thị.
b) Đồ thị có chu trình Euler không? Có đường đi Euler không?

- **a)** Theo định lí bắt tay:
  $$2\lvert E \rvert = 2 + 2 + 3 + 3 + 4 + 4 = 18 \implies \lvert E \rvert = 9 \text{ (cạnh)}.$$
- **b)** Đồ thị có $2$ đỉnh bậc lẻ (hai đỉnh bậc $3$). Vì đồ thị liên thông:
  - **Không có chu trình Euler** (vì không phải mọi đỉnh đều bậc chẵn).
  - **Có đường đi Euler** (bắt đầu từ một đỉnh bậc $3$ và kết thúc ở đỉnh bậc $3$ còn lại).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đồ thị đầy đủ $K_5$).** Xét đồ thị $K_5$ gồm $5$ đỉnh, trong đó **hai đỉnh bất kì đều được nối với nhau bởi đúng $1$ cạnh**.
a) Tính bậc của mỗi đỉnh và tổng số cạnh của $K_5$.
b) Đồ thị $K_5$ có chu trình Euler và chu trình Hamilton không?

- **a)** Mỗi đỉnh nối với $4$ đỉnh còn lại nên mọi đỉnh đều có bậc $4$ ($\deg(v) = 4$).
  Tổng bậc là $5 \cdot 4 = 20 \implies$ số cạnh là $\lvert E \rvert = \dfrac{20}{2} = 10$ (cạnh).
- **b)**
  - Vì $K_5$ liên thông và cả $5$ đỉnh đều có bậc chẵn ($4$), $K_5$ **có chu trình Euler**.
  - Đánh số $5$ đỉnh là $1, 2, 3, 4, 5$. Vì mọi cặp đỉnh đều có cạnh nối, đường đi $1 \to 2 \to 3 \to 4 \to 5 \to 1$ là một **chu trình Hamilton** qua đủ $5$ đỉnh!
</div>

## Ứng dụng

Từ một bài toán đi dạo thế kỉ XVIII, lí thuyết đồ thị đã trở thành phần chính của công nghệ hiện đại:
- **Thuật toán vẽ một nét (One-stroke drawing) và robot quét dọn / in mạch điện:** Đầu phun hoặc robot quét đường phố muốn đi qua mọi tuyến đường (cạnh) đúng $1$ lần để tiết kiệm nhiên liệu tối đa chính là tìm đường đi/chu trình Euler.
- **Bài toán người giao hàng (TSP) và giao vận (Logistics):** Xe giao hàng muốn ghé qua tất cả các điểm khách hàng (đỉnh) mỗi điểm đúng $1$ lần với tổng quãng đường ngắn nhất — đây là bài toán tìm chu trình Hamilton có trọng số nhỏ nhất.
- **Mạng xã hội và xếp lịch thi đấu:** Mô hình hóa người dùng là đỉnh, quan hệ bạn bè là cạnh; định lí bắt tay bảo đảm số người có số lượng bạn bè lẻ trong bất kì mạng xã hội nào luôn là số chẵn!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa định lí bắt tay trong đồ thị]({{ site.baseurl }}/public/images/chapter51/ex_51_03_handshake_graph.svg)

**Bài 1.** Một đồ thị có $7$ đỉnh và $11$ cạnh. Tính tổng bậc của tất cả $7$ đỉnh trong đồ thị đó.

<details markdown="1">
<summary>Đáp án</summary>

Theo định lí bắt tay, tổng bậc các đỉnh là $2\lvert E \rvert = 2 \cdot 11 = 22$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Trong một buổi họp mặt có $9$ người, liệu có thể xảy ra trường hợp mỗi người đều bắt tay với đúng $3$ người khác không? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

**Không thể.** Coi mỗi người là $1$ đỉnh và mỗi cái bắt tay là $1$ cạnh. Nếu mỗi người bắt tay đúng $3$ người thì mỗi đỉnh có bậc $3$, tổng bậc của $9$ đỉnh là $9 \cdot 3 = 27$ (số lẻ), mâu thuẫn với định lí bắt tay (tổng bậc luôn là số chẵn $2\lvert E \rvert$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Một đồ thị liên thông có $5$ đỉnh với bậc lần lượt là $2, 2, 2, 4, 4$.
a) Tính số cạnh của đồ thị.
b) Đồ thị có chu trình Euler không? Có thể bỏ bớt đúng $1$ cạnh để đồ thị mất chu trình Euler nhưng vẫn còn đường đi Euler không?

<details markdown="1">
<summary>Đáp án</summary>

a) Tổng bậc: $2 + 2 + 2 + 4 + 4 = 14 \implies$ số cạnh là $\dfrac{14}{2} = 7$ cạnh.

b) Vì đồ thị liên thông và cả $5$ đỉnh đều có bậc chẵn nên đồ thị **có chu trình Euler**.
Nếu bỏ đi $1$ cạnh nối hai đỉnh $u, v$ bất kì (mà vẫn giữ đồ thị liên thông), bậc của $u$ và $v$ đều giảm đi $1$ (trở thành bậc lẻ), các đỉnh còn lại giữ nguyên bậc chẵn. Khi đó đồ thị có đúng **$2$ đỉnh bậc lẻ**, nên không còn chu trình Euler nhưng **vẫn còn đường đi Euler** từ $u$ đến $v$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Xét hình vẽ một chiếc "phong bì thư mở nắp" gồm hình vuông $ABCD$ có hai đường chéo $AC, BD$ (giao nhau tại $O$) và thêm đỉnh $S$ nối với $A, B$ (tạo nắp tam giác $SAB$). Coi các giao điểm $A, B, C, D, O, S$ là các đỉnh. Có thể vẽ liền một nét (không nhấc bút, không tô lại cạnh nào) toàn bộ hình này không?

<details markdown="1">
<summary>Đáp án</summary>

Tính bậc tại từng đỉnh:
- $\deg(S) = 2$ (nối $A, B$).
- $\deg(O) = 4$ (nối $A, B, C, D$).
- $\deg(A) = 4$ (nối $S, B, D, O$); $\deg(B) = 4$ (nối $S, A, C, O$).
- $\deg(C) = 3$ (nối $B, D, O$); $\deg(D) = 3$ (nối $A, C, O$).

Đồ thị liên thông này có đúng **$2$ đỉnh bậc lẻ** ($C$ và $D$). Vì vậy **có thể** vẽ liền một nét (bắt đầu từ $C$ và kết thúc ở $D$, hoặc ngược lại)!

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Trong bài toán $7$ cây cầu Königsberg (có $4$ đỉnh bậc lẻ $3, 3, 3, 5$), nếu chính quyền thành phố muốn xây thêm **ít nhất bao nhiêu cây cầu** mới (và xây nối giữa hai vùng đất nào) để người dân có thể đi qua tất cả các cây cầu mỗi cầu đúng $1$ lần và quay về đúng nơi xuất phát?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một đồ thị có $5$ đỉnh với bậc lần lượt là $2, 2, 3, 3, 4$. Đồ thị này có bao nhiêu cạnh và có đường đi Euler không (giả sử liên thông)?

<details>
<summary>Đáp án</summary>

Tổng bậc: $2 + 2 + 3 + 3 + 4 = 14 \implies$ số cạnh là $\dfrac{14}{2} = 7$ cạnh.
Vì đồ thị có đúng **$2$ đỉnh bậc lẻ** (hai đỉnh bậc $3$) nên **có đường đi Euler** (bắt đầu từ một đỉnh bậc $3$ và kết thúc ở đỉnh bậc $3$ kia).

</details>

**Bài tập 2 (Vận dụng).** Có thể vẽ một hình gồm $6$ đường nối sao cho tại mỗi đỉnh trong $5$ đỉnh của hình đều có đúng $3$ đường nối tới nó không?

<details>
<summary>Đáp án</summary>

**Không thể**, vì tổng bậc của $5$ đỉnh sẽ là $5 \cdot 3 = 15$ (là số lẻ!), trái với định lí tổng bậc luôn là số chẵn ($2\lvert E \rvert$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định lí bắt tay:** $\sum \deg(v) = 2\lvert E \rvert$ (tổng bậc luôn chẵn, số đỉnh bậc lẻ luôn chẵn).
- **Euler (qua mọi cạnh $1$ lần):** Chu trình Euler $\iff 0$ đỉnh bậc lẻ; Đường đi Euler $\iff 0$ hoặc $2$ đỉnh bậc lẻ (trên đồ thị liên thông).
- **Hamilton (qua mọi đỉnh $1$ lần):** Tìm đường đi hoặc chu trình ghé thăm tất cả các đỉnh đúng $1$ lần.
</div>
