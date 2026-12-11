---
layout: thtt_article
title: "Vận dụng hằng đẳng thức √(A²) = |A| vào giải toán"
slug: "04-van-dung-hang-dang-thuc-can-a-binh-bang-tri-tuyet-doi-a"
section: "Dành cho Trung học cơ sở"
author: "Tôn Nữ Bích Vân (GV THCS Nguyễn Khuyến, Đà Nẵng)"
issue: 269
month: "11"
year: 1999
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/269/04-van-dung-hang-dang-thuc-can-a-binh-bang-tri-tuyet-doi-a/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong chương I, Đại số 9, hằng đẳng thức $\sqrt{A^2} = |A|$ có nhiều vận dụng trong các bài tập từ đơn giản đến phức tạp.

Tuy nhiên, khi gặp dạng toán này, nhiều bạn thường lúng túng, ngay cả học sinh giỏi cũng gặp nhiều sai sót khi trình bày lời giải. Qua bài viết này tôi nêu một số loại toán thường gặp có thể vận dụng hai dạng biến đổi căn thức cơ bản sau đây:

Đưa ra ngoài dấu căn:
$$\sqrt{A^2} = |A| = \begin{cases} A & \text{nếu } A \ge 0 \\ -A & \text{nếu } A < 0 \end{cases}$$

Đưa vào trong dấu căn:
$$A\sqrt{B} = \begin{cases} \sqrt{A^2 B} & \text{nếu } A \ge 0 \\ -\sqrt{A^2 B} & \text{nếu } A < 0 \end{cases}$$

## Loại 1. Biến đổi đơn giản căn thức bậc hai

**Ví dụ 1.** Đưa thừa số ra ngoài dấu căn:
$$\sqrt{9x^4 y^2} = 3x^2 |y| = \begin{cases} 3x^2 y & \text{nếu } y \ge 0 \\ -3x^2 y & \text{nếu } y < 0 \end{cases}$$

**Ví dụ 2.** Đưa thừa số vào trong dấu căn:
$$x\sqrt{2y} = \begin{cases} \sqrt{2x^2 y} & \text{nếu } x \ge 0 \\ -\sqrt{2x^2 y} & \text{nếu } x < 0 \end{cases}$$

Một số bạn thường nhầm ở trường hợp thứ hai.

## Loại 2. Tính giá trị của một biểu thức

**Ví dụ 1.** Tính $\sqrt{8 - 2\sqrt{7}}$.

**Giải.**
$$\sqrt{8 - 2\sqrt{7}} = \sqrt{7 - 2\sqrt{7} + 1} = \sqrt{(\sqrt{7} - 1)^2} = |\sqrt{7} - 1| = \sqrt{7} - 1 \quad (\text{vì } \sqrt{7} - 1 > 0).$$

Có thể đặt $\sqrt{8 - 2\sqrt{7}} = a + b\sqrt{7}$ với các số nguyên $a, b$ rồi bình phương hai vế để tính $a, b$? Tương tự, hãy tính $\sqrt{2002 + 2\sqrt{2000 - 2\sqrt{1999}}}$.

**Ví dụ 2.** Tính giá trị của $A = 3x - 1 - \sqrt{4x^2 - 12x + 9}$ với $x = 1999$.

**Giải.** $A = 3x - 1 - \sqrt{(2x - 3)^2} = 3x - 1 - |2x - 3|$.  
Với $x = 1999$ thì $2x - 3 > 0$ nên $A = 3x - 1 - (2x - 3) = x + 2$. Lúc đó $A$ có giá trị là $1999 + 2 = 2001$.

## Loại 3. Rút gọn một biểu thức

**Ví dụ 1.** Rút gọn $B = \sqrt{3x - 4 - 2\sqrt{3x - 5}}$.

**Giải.** Điều kiện $x \ge \dfrac{5}{3}$. Biến đổi:
$$B = \sqrt{3x - 5 - 2\sqrt{3x - 5} + 1} = \sqrt{(\sqrt{3x - 5} - 1)^2} = |\sqrt{3x - 5} - 1|.$$

Nếu $\sqrt{3x - 5} - 1 \ge 0$ hay $\sqrt{3x - 5} \ge 1$ hay $x \ge 2$ thì $B = \sqrt{3x - 5} - 1$.

Nếu $\sqrt{3x - 5} - 1 < 0$ hay $x < 2$ thì $B = 1 - \sqrt{3x - 5}$.

Vậy:
$$B = \begin{cases} \sqrt{3x - 5} - 1 & \text{nếu } x \ge 2 \\ 1 - \sqrt{3x - 5} & \text{nếu } \dfrac{5}{3} \le x < 2 \end{cases}$$

Có thể đặt $B = a + b\sqrt{3x - 5}$ với các số nguyên $a, b$ rồi tính $a, b$?

**Ví dụ 2.** Rút gọn $C = \dfrac{\sqrt{x^2 + 4x + 4}}{|x| - 2}$.

**Giải.** $C = \dfrac{\sqrt{(x + 2)^2}}{|x| - 2} = \dfrac{|x + 2|}{|x| - 2}$ (đk: $x \ne \pm 2$).

Lập bảng khử dấu giá trị tuyệt đối:

| $x$ | | $-2$ | | $0$ | |
|---|---|---|---|---|---|
| $\lvert x + 2 \rvert$ | $-(x + 2)$ | $0$ | $x + 2$ | $2$ | $x + 2$ |
| $\lvert x \rvert - 2$ | $-x - 2$ | $0$ | $-x - 2$ | $-2$ | $x - 2$ |

Từ đó tính được:
$$C = \begin{cases} 1 & \text{nếu } x < -2 \\ -1 & \text{nếu } -2 < x < 0 \\ \dfrac{x + 2}{x - 2} & \text{nếu } x \ge 0 \text{ và } x \ne 2 \end{cases}$$

Có thể đưa mẫu số $|x| - 2$ vào trong dấu căn?

## Loại 4. Chứng minh một đẳng thức

**Ví dụ 1.** Chứng minh $2\sqrt{2 + \sqrt{3}} = \sqrt{6} + \sqrt{2}$ $(*)$.

**Giải.** Biến đổi vế trái:
$$2\sqrt{2 + \sqrt{3}} = \sqrt{4(2 + \sqrt{3})} = \sqrt{8 + 4\sqrt{3}} = \sqrt{6 + 2\sqrt{12} + 2} = \sqrt{(\sqrt{6} + \sqrt{2})^2} = |\sqrt{6} + \sqrt{2}| = \sqrt{6} + \sqrt{2}.$$
Vậy: $2\sqrt{2 + \sqrt{3}} = \sqrt{6} + \sqrt{2}$.

Có thể biến đổi $\sqrt{2}\sqrt{4 + 2\sqrt{3}} = \sqrt{2}(\sqrt{3} + 1)$ hoặc bình phương của hai vế của $(*)$?

**Ví dụ 2.** Chứng minh $\sqrt{6 + \sqrt{11}} - \sqrt{6 - \sqrt{11}} = \sqrt{2}$.

**Giải.** Đặt vế trái là $A$, ta có:
$$\sqrt{2}A = \sqrt{12 + 2\sqrt{11}} - \sqrt{12 - 2\sqrt{11}} = \sqrt{(\sqrt{11} + 1)^2} - \sqrt{(\sqrt{11} - 1)^2} = |\sqrt{11} + 1| - |\sqrt{11} - 1| = 2.$$
(Suy ra $A = \sqrt{2}$). Có thể tính $A^2$?

## Loại 5. Giải phương trình

**Ví dụ.** Giải phương trình $\sqrt{x - 2 + 2\sqrt{x - 3}} + \sqrt{x + 6 + 6\sqrt{x - 3}} = 3$.

**Giải.** Điều kiện $x \ge 3$. Biến đổi vế trái thành:
$$\begin{aligned}
\sqrt{x - 3 + 2\sqrt{x - 3} + 1} + \sqrt{x - 3 + 6\sqrt{x - 3} + 9}
&= \sqrt{(\sqrt{x - 3} + 1)^2} + \sqrt{(\sqrt{x - 3} + 3)^2} \\
&= |\sqrt{x - 3} + 1| + |\sqrt{x - 3} + 3| \\
&= \sqrt{x - 3} + 1 + \sqrt{x - 3} + 3 \\
&= 4 + 2\sqrt{x - 3} \ge 4.
\end{aligned}$$
Vậy phương trình vô nghiệm.

## Loại 6. Tìm giá trị của biến thỏa mãn điều kiện cho trước

**Ví dụ.** Cho $M = 4x - 1 - \sqrt{9x^2 - 12x + 4}$. Tìm $x$ để $M = 3$.

**Giải.** $M = 4x - 1 - \sqrt{(3x - 2)^2} = 4x - 1 - |3x - 2|$.

Xét dấu của $3x - 2$ ta tính được:
$$M = \begin{cases} x + 1 & \text{nếu } x \ge \dfrac{2}{3} \\ 7x - 3 & \text{nếu } x < \dfrac{2}{3} \end{cases}$$

- Với $x \ge \dfrac{2}{3}$ thì $M = 3 \iff x + 1 = 3 \iff x = 2$: thích hợp.
- Với $x < \dfrac{2}{3}$ thì $M = 3 \iff 7x - 3 = 3 \iff x = \dfrac{6}{7}$: loại vì không thỏa mãn $x < \dfrac{2}{3}$.

Vậy: $M = 3$ khi $x = 2$. Có thể viết $4x - 4 = \sqrt{9x^2 - 12x + 4}$ rồi bình phương hai vế?

## Loại 7. Tìm cực trị của một biểu thức đại số

**Ví dụ.** Tìm giá trị nhỏ nhất của $D = \sqrt{1 - 4x + 4x^2} + \sqrt{4x^2 - 12x + 9}$.

**Giải.** $D = \sqrt{(1 - 2x)^2} + \sqrt{(2x - 3)^2}$.
$$D = |1 - 2x| + |2x - 3| \ge |1 - 2x + 2x - 3| = 2.$$
Đẳng thức xảy ra $\iff (1 - 2x)(2x - 3) \ge 0$.

Lập bảng xét dấu:

| $x$ | | $\dfrac{1}{2}$ | | $\dfrac{3}{2}$ | |
|---|---|---|---|---|---|
| $1 - 2x$ | $+$ | $0$ | $-$ | | $-$ |
| $2x - 3$ | $-$ | | $-$ | $0$ | $+$ |
| $(1 - 2x)(2x - 3)$ | $-$ | $0$ | $+$ | $0$ | $-$ |

$$(1 - 2x)(2x - 3) \ge 0 \iff \frac{1}{2} \le x \le \frac{3}{2}.$$
Vậy: $\text{GTNN } D = 2 \iff \dfrac{1}{2} \le x \le \dfrac{3}{2}$.

Các bài tập ở các ví dụ trên có thể còn nhiều cách giải khác, trong phạm vi bài viết này, chỉ xin trình bày cách giải có thể vận dụng hằng đẳng thức $\sqrt{A^2} = |A|$ và gợi ý một vài cách khác. Mong rằng các bạn có thể củng cố, khắc sâu và vận dụng thành thạo, linh hoạt khi gặp các dạng toán biến đổi biểu thức có dấu căn.

---

### Thư từ muôn nơi

> Báo Toán học và Tuổi trẻ là người bạn không thể thiếu được trong quá trình học tập và trưởng thành của học sinh yêu thích Toán học ở các tỉnh thành phía Nam. Báo cũng là người trợ thủ đắc lực cho đội ngũ giáo viên Toán chúng tôi trong quá trình giảng dạy và bồi dưỡng học sinh giỏi. Mong rằng báo sẽ đến tay bạn đọc các tỉnh phía Nam một cách nhanh nhất và mở rộng thêm nội dung về Toán học đồng thời nâng cao thêm nội dung Vật Lí. Chúng tôi phấn đấu để mỗi học sinh các lớp chuyên Toán, Lí đều sẽ nhận được một tờ báo mỗi tháng. Sau mỗi năm tòa soạn báo nên nghiên cứu việc xuất bản một bộ đóng thành tập của năm đó để bạn đọc dễ lưu trữ như sách. Chúc báo luôn luôn kịp thời đổi mới để ngày càng xứng đáng với lòng tin yêu của các bạn trẻ.
>
> **Nhà giáo Ưu tú TRẦN ANH DŨNG**  
> *Hiệu trưởng Trường PTTH chuyên Lương Thế Vinh, Đồng Nai*
