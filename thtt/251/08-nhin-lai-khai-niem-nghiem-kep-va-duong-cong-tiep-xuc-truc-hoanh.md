---
layout: thtt_article
title: "Nhìn lại khái niệm nghiệm kép của phương trình và vấn đề đường cong tiếp xúc với trục hoành"
slug: "08-nhin-lai-khai-niem-nghiem-kep-va-duong-cong-tiep-xuc-truc-hoanh"
section: "Diễn đàn dạy và học toán"
author: "Dương Quốc Việt (Hà Nội)"
issue: 251
month: "05"
year: 1998
magazine_pages: "16–17"
pages: "16–17"
lang: vi
permalink: /thtt/251/08-nhin-lai-khai-niem-nghiem-kep-va-duong-cong-tiep-xuc-truc-hoanh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/251/photos/dien-dan-day-va-hoc-toan.webp' | relative_url }}" alt="Diễn đàn dạy và học toán — THTT Số 251">
</figure>

Chúng ta biết rằng điều kiện để parabol $y = ax^2 + bx + c$ tiếp xúc với trục hoành là phương trình $y = ax^2 + bx + c = 0$ có nghiệm kép và do đó tương đương với biệt thức $\Delta = b^2 - 4ac = 0$. Đây là kết quả mà bạn đã quen biết từ khi học lớp 10. Tuy ở thời điểm đó Sách Giáo Khoa không định nghĩa chính xác thế nào là parabol tiếp xúc với trục hoành, nhưng nhiều bạn đã trực giác đúng đắn rằng parabol tiếp xúc với trục hoành khi đỉnh của nó nằm trên trục hoành. Từ kết quả này của đa thức bậc 2, người ta đã sử dụng thành công trong việc giải một số bài toán về các đường conic.

Nhưng thật đáng tiếc bởi từ đó không ít người đã sử dụng một cách tùy tiện kết quả trên sang cả các đường cong khác. Hơn thế nữa trong một số cuốn sách các tác giả của nó đã khẳng định không một chút do dự rằng: *"Điều kiện cần và đủ để đồ thị hàm số $y = f(x)$ tiếp xúc với trục hoành là phương trình $f(x) = 0$ có nghiệm kép"*. Để thấy rõ cái sai trong lập luận trên, bạn hãy bình tĩnh cùng chúng tôi trở lại hai khái niệm rất cơ bản là *nghiệm bội của đa thức* và *đường cong $y = f(x)$ tiếp xúc với trục hoành*.

## Nghiệm bội của đa thức là gì?

Từ *Kép* nếu theo nghĩa chỉ số lượng thì nó tương đương với $2$. Đối với phương trình bậc 2 số nghiệm tối đa của nó là $2$, vì vậy hai nghiệm trùng nhau được gọi là nghiệm kép. Với đa thức bậc cao hơn 2 có thể xuất hiện nhiều nghiệm trùng nhau và người ta đã đưa ra khái niệm nghiệm bội để chỉ số lượng các nghiệm giống nhau của đa thức.

Ưu thế đặc biệt của đa thức là ở chỗ: Nếu đa thức $P(x)$ nhận $\alpha$ làm nghiệm thì $P(x) = (x - \alpha)q(x)$ trong đó $q(x)$ cũng là đa thức. Nhờ kết quả này người ta có thể định nghĩa nghiệm bội của đa thức trên tập số thực như sau:

Đa thức bậc $\ge 1$: $P(x) = a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0$ nhận số thực $\alpha$ làm **nghiệm bội $k$** ($k$ nguyên dương) nếu như $P(x) = (x - \alpha)^k Q(x)$ trong đó $Q(x)$ cũng là một đa thức với $Q(\alpha) \ne 0$. Trong trường hợp đặc biệt nghiệm bội 2 được gọi là **nghiệm kép** còn nghiệm bội 1 được gọi là **nghiệm đơn**.

Nếu kí hiệu $P^{(i)}(x)$ là đạo hàm cấp $i$ của đa thức $P(x)$ thì bạn có thể chứng minh một cách không khó khăn lắm cho kết quả dưới đây.

**Mệnh đề 1.** *Điều kiện cần và đủ để đa thức $P(x)$ nhận $\alpha$ làm nghiệm bội $k$ là $P(\alpha) = 0$, $P^{(1)}(\alpha) = 0$, $\dots$, $P^{(k-1)}(\alpha) = 0$ và $P^{(k)}(\alpha) \ne 0$.*

## Khi nào đường cong tiếp xúc với trục hoành?

Nếu dựa vào định nghĩa tiếp tuyến của đường cong $y = f(x)$ tại một điểm trong các sách Giải tích thì đồ thị hàm số $y = f(x)$ tiếp xúc với trục hoành nếu nó nhận trục hoành làm tiếp tuyến. Nhớ lại rằng, phương trình của trục hoành là $y = 0$ nên đồ thị $y = f(x)$ tiếp xúc với trục hoành tại điểm có hoành độ $x_0$ khi và chỉ khi $f(x_0) = f'(x_0) = 0$. Và ta có mệnh đề sau:

**Mệnh đề 2.** *Đồ thị hàm số $y = f(x)$ tiếp xúc với trục hoành khi và chỉ khi hệ phương trình $f(x) = f'(x) = 0$ có nghiệm.*

Nếu kết hợp mệnh đề 1 và mệnh đề 2, ta sẽ nhận được kết quả về mối quan hệ giữa tính tiếp xúc với trục hoành của một đa thức và nghiệm bội.

**Mệnh đề 3.** *Đồ thị hàm đa thức bậc cao hơn 1 $P(x) = a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0$ tiếp xúc với trục hoành khi và chỉ khi $P(x)$ có nghiệm bội $\ge 2$ (hay có ít nhất hai nghiệm trùng nhau).*

## Nhìn lại những sai lầm

Nếu cho rằng điều kiện để đồ thị hàm số $y = f(x)$ tiếp xúc với trục hoành là phương trình $f(x) = 0$ có nghiệm kép hoặc là có nghiệm bội $\ge 2$ thì sẽ ra sao? Sau đây chúng tôi sẽ dẫn ra một vài ví dụ điển hình minh họa cho sai lầm đó.

- **Ví dụ 1.** Đồ thị hàm số $y = 0$ tiếp xúc với trục hoành, nhưng chẳng lẽ phương trình $0 = 0$ có nghiệm kép hay có nghiệm bội $\ge 2$ hay sao???
- **Ví dụ 2.** Đồ thị $y = x^3$ tiếp xúc với trục hoành tại $x = 0$, nhưng phương trình $x^3 = 0$ lại có nghiệm bội 3 chứ đâu là nghiệm kép!
- **Ví dụ 3.** Đồ thị hàm số $y = \sin x - x$ tiếp xúc với trục hoành tại $x = 0$ vì $y(0) = y'(0) = 0$, nhưng có lẽ nào ta lại nói phương trình $\sin x - x = 0$ có nghiệm kép hay nghiệm bội! vân vân và vân vân...!

Một sai lầm tinh tế hơn mà chúng ta có thể tìm thấy trong không ít tài liệu có liên quan đến những bài toán dành cho các bạn ôn thi vào các trường Đại học là lập luận sau đây: *"Hàm bậc 3 $f(x) = (x - x_0)(ax^2 + bx + c)$ tiếp xúc với trục hoành khi và chỉ khi phương trình $f(x) = 0$ có nghiệm kép và điều đó tương đương với tam thức $ax^2 + bx + c$ nhận $x_0$ làm nghiệm hoặc có nghiệm kép, tức là:*
$$\left[\begin{array}{l} ax_0^2 + bx_0 + c = 0 \\ \Delta = b^2 - 4ac = 0 \end{array}\right."$$

Tế nhị là ở chỗ cả hai bước của lập luận trên đều sai nhưng kết quả cuối cùng lại đúng. Thật vậy, bạn hãy cùng chúng tôi xem xét lại từng bước của lập luận này.

Đồ thị của hàm $f(x) = (x - x_0)(ax^2 + bx + c)$ tiếp xúc với trục hoành khi và chỉ khi phương trình $(x - x_0)(ax^2 + bx + c) = 0$ có ít nhất hai nghiệm trùng nhau (Mệnh đề 3), điều đó tương đương với:
$$\left[\begin{array}{l} ax_0^2 + bx_0 + c = 0 \\ \Delta = b^2 - 4ac = 0 \end{array}\right. \qquad (1)$$

Bạn cũng có thể dùng Mệnh đề 2 để chứng minh kết quả này. Bây giờ ta chuyển qua xem xét bước 2.

Phương trình bậc 3 $(x - x_0)(ax^2 + bx + c) = 0$ có nghiệm kép thì nghiệm kép đó là $x_0$ hoặc khác $x_0$. Nếu nghiệm kép là $x_0$ thì phương trình $ax^2 + bx + c = 0$ phải có một nghiệm $x_0$ và một nghiệm khác $x_0$. Nếu $(x - x_0)(ax^2 + bx + c) = 0$ có nghiệm kép khác $x_0$ thì nó chính là nghiệm kép của phương trình $ax^2 + bx + c = 0$. Vậy $(x - x_0)(ax^2 + bx + c) = 0$ có nghiệm kép khi và chỉ khi:
$$\left[\begin{array}{l} \begin{cases} ax_0^2 + bx_0 + c = 0 \\ \Delta = b^2 - 4ac > 0 \end{cases} \\[10pt] \begin{cases} ax_0^2 + bx_0 + c \ne 0 \\ \Delta = b^2 - 4ac = 0 \end{cases} \end{array}\right. \qquad (2)$$

Bạn có thể dùng Mệnh đề 1 để kiểm tra kết quả này.

- **Ví dụ 4.** Cho hàm số $f(x) = (x - 1)(x^2 - 2mx + m)$.
  - (i) Tìm $m$ để phương trình $f(x) = 0$ có nghiệm kép. Đáp số: $m = 0$.
  - (ii) Tìm $m$ để đồ thị hàm số tiếp xúc với trục hoành. Đáp số: $\left[\begin{array}{l} m = 0 \\ m = 1 \end{array}\right.$.

Điều kiện (1) và điều kiện (2) có lẽ nào lại tương đương!

Các bạn thân mến! Hóa ra là lập luận: *"Điều kiện để đường cong $y = f(x)$ tiếp xúc với trục hoành tương đương với phương trình $f(x) = 0$ có nghiệm kép"* chỉ có thể tin cậy được trên các hàm bậc 2, còn đối với các đường cong khác cần phải được xem xét lại cho chuẩn mực.

> **L.T.S.** Bài viết này làm sáng tỏ một vấn đề hiện nay đang nhầm lẫn ở nhiều trường PTTH. Tuy nhiên, ở chương trình toán PTTH không có khái niệm nghiệm bội, nên nhiều người đã lạm dụng hai chữ "nghiệm kép" sang cả những trường hợp nghiệm bội lớn hơn 2. Mong các bạn tiếp tục trao đổi giải pháp cho vấn đề này.
