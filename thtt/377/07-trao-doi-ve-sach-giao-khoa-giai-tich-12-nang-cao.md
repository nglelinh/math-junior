---
layout: thtt_article
title: "Trao đổi về sách giáo khoa Giải tích 12 nâng cao (Tiếp theo kì trước)"
slug: "07-trao-doi-ve-sach-giao-khoa-giai-tich-12-nang-cao"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Huy Đoan (Chủ biên SGK Giải tích 12 Nâng cao)"
issue: 377
month: "11"
year: 2008
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/377/07-trao-doi-ve-sach-giao-khoa-giai-tich-12-nang-cao/
---

### Vấn đề 3

*Trong chương trình Đại số 10 (chuẩn và nâng cao) đã không đề cập đến định lí đảo về dấu của tam thức bậc hai. Vậy phải giải bài toán sau đây như thế nào?*

**Bài toán** *(trích bài tập 58, Đại số và Giải tích nâng cao, trang 56):* Với giá trị nào của $m$ thì đường thẳng $(d_m)$ đi qua điểm $A(-2 ; 2)$ và có hệ số góc $m$ cắt đồ thị $(C)$ của hàm số $y = \dfrac{2x - 1}{x + 1}$ tại hai điểm thuộc hai nhánh của đồ thị?

**Trả lời.** Xin giới thiệu hai cách giải bài toán trên mà không cần sử dụng định lí đảo về dấu của tam thức bậc hai.

- **Cách 1 (giải trực tiếp).** Phương trình của $(d_m)$ là $y = mx + 2m + 2$. Hoành độ giao điểm của $(C)$ và $(d_m)$ là nghiệm của phương trình
$$\frac{2x - 1}{x + 1} = mx + 2m + 2,$$
tức là nghiệm khác $-1$ của phương trình
$$mx^2 + 3mx + 2m + 3 = 0. \qquad (1)$$

Đường thẳng $(d_m)$ cắt $(C)$ tại hai điểm thuộc hai nhánh của $(C)$ tức là $(d_m)$ cắt $(C)$ tại hai điểm nằm khác phía của nhau đối với đường tiệm cận đứng $x = -1$. Điều đó xảy ra khi và chỉ khi phương trình $(1)$ có hai nghiệm $x_1, x_2$ và
$$x_1 < -1 < x_2. \qquad (2)$$

Đặt $x = t - 1$, phương trình $(1)$ trở thành phương trình $mt^2 + mt + 3 = 0$ (ẩn $t$) và điều kiện $(2)$ trở thành: Phương trình $mt^2 + mt + 3 = 0$ có hai nghiệm trái dấu. $\qquad (3)$

Áp dụng định lí Viète, ta có $(3)$ xảy ra khi và chỉ khi $m < 0$.

- **Cách 2 (dùng phép tịnh tiến hệ tọa độ).** Dễ thấy $(C)$ có tiệm cận đứng là đường thẳng $x = -1$ và tiệm cận ngang $y = 2$. Ta sẽ tịnh tiến hệ tọa độ sao cho gốc tọa độ trùng với giao điểm hai tiệm cận, tức là trùng với điểm $I(-1 ; 2)$. Muốn vậy, ta thực hiện phép chuyển hệ tọa độ sau:
$$\begin{cases} x = X - 1 \\ y = Y + 2. \end{cases}$$

Trong hệ tọa độ mới $IXY$, đường cong $(C)$ có phương trình
$$Y = \frac{2(X - 1) - 1}{(X - 1) + 1} - 2, \quad \text{hay} \quad Y = \frac{-3}{X};$$
còn đường thẳng $(d_m)$ có phương trình
$$Y = m(X - 1) + 2m + 2 - 2, \quad \text{hay} \quad Y = mX + m.$$

Đường thẳng $(d_m)$ cắt $(C)$ tại hai điểm thuộc hai nhánh của $(C)$ khi và chỉ khi phương trình (ẩn $X$) $\dfrac{-3}{X} = mX + m$ có hai nghiệm trái dấu. Từ đó ta thu được kết quả như cách 1.

### Vấn đề 4

*Trong bài "Khảo sát và vẽ đồ thị của một số hàm đa thức", SGK Giải tích 12 nâng cao có đề cập đến khái niệm điểm uốn của đồ thị, nhưng không nói đến tính lồi lõm của đường cong. Vậy giáo viên cần giải thích vai trò của điểm uốn trong việc vẽ đồ thị của hàm số như thế nào?*

**Trả lời.** Sách giáo khoa *Giải tích 12 nâng cao* đã viết theo đúng chương trình là không đưa khái niệm lồi lõm của đường cong vào bài học chính thức, mặc dù có đề cập đến khái niệm điểm uốn của đồ thị hàm số. Mục đích chủ yếu của việc đưa khái niệm điểm uốn là để giúp học sinh vẽ đồ thị được dễ dàng hơn. Điều này được hiểu như sau:

- Trước hết điểm uốn là một điểm thuộc đồ thị hàm số. Do đó nó cũng được coi là một điểm đặc biệt cần phải xác định khi vẽ đồ thị.
- Đối với hàm số bậc ba, điểm uốn còn là tâm đối xứng của đồ thị. Điều này đã được khẳng định trong SGK (tr. 39). Khi vẽ đồ thị của hàm số bậc ba, học sinh cần vận dụng tính chất này để nhanh chóng xác định một số điểm đặc biệt khác. Ví dụ: Nếu đồ thị cắt trục hoành tại điểm $A(-4 ; 0)$ và có điểm uốn là $I(-1 ; 2)$ thì chắc chắn đồ thị còn phải đi qua điểm đối xứng với $A$ qua $I$, tức là điểm $A'(2 ; 4)$. Hơn nữa, giáo viên nên yêu cầu học sinh thể hiện được tính đối xứng của đồ thị hàm số bậc ba qua đồ thị của nó.
- Theo chương trình, học sinh chỉ khảo sát và vẽ đồ thị hai loại hàm số có liên quan đến điểm uốn. Giáo viên nên tổng kết để học sinh hiểu được các dạng đồ thị có thể có của hai loại hàm số đó. Khi đã nắm được các dạng đồ thị, trên cơ sở khảo sát chiều biến thiên của hàm số, học sinh có thể dễ dàng vẽ đồ thị mà không cần hiểu khái niệm lồi lõm của đường cong.

Ngoài ra, đối với học sinh khá và giỏi, giáo viên nên giới thiệu bài đọc thêm "Tính lồi lõm và điểm uốn của đường cong" (*Giải tích 12 nâng cao*, tr. 59) để học sinh hiểu thêm ý nghĩa hình học của khái niệm này.
