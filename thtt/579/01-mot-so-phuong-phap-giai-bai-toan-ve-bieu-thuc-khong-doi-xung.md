---
layout: thtt_article
title: "Một số phương pháp giải bài toán về biểu thức không đối xứng liên quan đến nghiệm phương trình bậc hai"
slug: "mot-so-phuong-phap-giai-bai-toan-ve-bieu-thuc-khong-doi-xung"
section: "Dành cho Trung học Cơ sở"
author: "Lý Văn Công (Sở Giáo dục và Đào tạo Hải Phòng)"
issue: 579
month: 9
year: 2025
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/579/mot-so-phuong-phap-giai-bai-toan-ve-bieu-thuc-khong-doi-xung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong chương trình toán lớp 9, việc đánh giá giá trị của biểu thức $$A = f(x_1, x_2)$$ khi $$x_1, x_2$$ là hai nghiệm của phương trình bậc hai $$ax^2 + bx + c = 0$$ (với $$a \ne 0$$) là một bài toán thường gặp. Nếu $$f(x_1, x_2)$$ là một biểu thức đối xứng, nghĩa là $$f(x_1, x_2) = f(x_2, x_1)$$, thì bài toán trở nên đơn giản hơn nhờ định lý Viète. Cụ thể, ta có thể biểu diễn $$A$$ thông qua tổng và tích của hai nghiệm:

$$x_1 + x_2 = -\frac{b}{a}, \quad x_1 x_2 = \frac{c}{a}.$$

Khi đó, giá trị của $$A$$ có thể được tính trực tiếp mà không cần giải phương trình để tìm $$x_1, x_2$$.

Tuy nhiên, khi biểu thức $$A = f(x_1, x_2)$$ không đối xứng, các phương pháp truyền thống dựa trên tổng và tích hai nghiệm không còn hiệu quả. Trong bài viết này, chúng tôi trình bày một số phương pháp nhằm xử lý các biểu thức không đối xứng theo hai nghiệm, giúp đơn giản hóa việc tính toán mà không cần tìm nghiệm cụ thể của phương trình.

## Phương pháp 1. Biến đổi biểu thức qua tổng, hiệu hai nghiệm

Một trong những kỹ thuật cơ bản và hiệu quả khi giải bài toán tính giá trị biểu thức liên quan đến hai nghiệm của phương trình bậc hai là đưa biểu thức đó về dạng phụ thuộc vào tổng và hiệu hai nghiệm. Với phương trình $$ax^2 + bx + c = 0$$ có hai nghiệm $$x_1, x_2$$, ta có thể sử dụng các hệ thức sau:

$$x_1 + x_2 = -\frac{b}{a}, \quad x_1 x_2 = \frac{c}{a},$$

$$\lvert x_1 - x_2 \rvert = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = \frac{\sqrt{\Delta}}{\lvert a \rvert}.$$

Việc biểu diễn lại biểu thức cần tính theo $$x_1 + x_2$$ và $$x_1 - x_2$$ giúp áp dụng định lý Viète và công thức hiệu hai nghiệm để rút gọn biểu thức một cách hiệu quả, đặc biệt khi không cần tìm nghiệm cụ thể.

**Thí dụ 1.** *Cho phương trình $$x^2 - 8x + 3 = 0$$ có hai nghiệm $$x_1, x_2$$ ($$x_1 > x_2$$). Không giải phương trình, tính giá trị của biểu thức:*

a) $$P = 4x_1 + 5x_2 - 7$$; $$\qquad$$ b) $$Q = 5x_1 - 8x_2 + 4$$.

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 8$$, $$x_1 x_2 = 3$$;

ii) $$x_1 - x_2 = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = \sqrt{64 - 12} = 2\sqrt{13}$$ (do $$x_1 > x_2$$). Do đó, ta có:

a) $$P = \frac{9}{2}(x_1 + x_2) - \frac{1}{2}(x_1 - x_2) - 7 = 29 - \sqrt{13}$$.

b) $$Q = -\frac{3}{2}(x_1 + x_2) + \frac{13}{2}(x_1 - x_2) + 4 = 13\sqrt{13} - 8$$.

**Lời bình.** Làm thế nào chúng ta tìm ra số $$\frac{9}{2}, -\frac{1}{2}$$ trong phân tích ở trên? Sau đây là phương pháp đồng nhất hệ số để tìm ra. Ta cần tìm $$m, n$$ sao cho:

$$4x_1 + 5x_2 = m(x_1 + x_2) + n(x_1 - x_2) = (m + n)x_1 + (m - n)x_2.$$

Đồng nhất hệ số của $$x_1, x_2$$ ở hai vế ta được:

$$\begin{cases} m + n = 4 \\ m - n = 5 \end{cases} \Leftrightarrow m = \frac{9}{2}, \; n = -\frac{1}{2}.$$

Tương tự, ta cũng tìm ra số $$-\frac{3}{2}, \frac{13}{2}$$ trong câu b).

**Thí dụ 2.** *Cho phương trình $$x^2 - 7x + 2 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ ($$x_1 > x_2$$). Không giải phương trình, tính giá trị của biểu thức*

$$A = \sqrt{2x_1 + 5x_2 + 6}.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 7$$, $$x_1 x_2 = 2$$.

ii) $$x_1 - x_2 = \sqrt{(x_1 - x_2)^2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = \sqrt{41}$$ (do $$x_1 > x_2$$). Khi đó, ta có:

$$A = \sqrt{2x_1 + 5x_2 + 6} = \sqrt{\frac{7}{2}(x_1 + x_2) - \frac{3}{2}(x_1 - x_2) + 6} = \sqrt{\frac{61}{2} - \frac{3\sqrt{41}}{2}}.$$

## Phương pháp 2. Thêm bớt nghiệm để làm xuất hiện mối liên hệ Viète

Khi biểu thức cần tính chỉ chứa một nghiệm của phương trình bậc hai (chẳng hạn $$x_1$$), ta khó có thể áp dụng trực tiếp định lý Viète vì thiếu thông tin về nghiệm còn lại. Trong những trường hợp này, một chiến lược hiệu quả là "thêm và bớt" nghiệm còn lại (chẳng hạn $$x_2$$) vào biểu thức, nhằm tạo ra các tổ hợp quen thuộc như $$x_1 + x_2$$, $$x_1 x_2$$, hoặc $$x_1 - x_2$$. Nhờ đó, ta có thể khai thác được các hệ thức Viète: $$x_1 + x_2 = -\frac{b}{a}$$, $$x_1 x_2 = \frac{c}{a}$$ để biểu diễn lại biểu thức ban đầu một cách đơn giản và thuận tiện hơn.

**Thí dụ 3.** *Cho phương trình $$x^2 - 9x + 1 = 0$$ có hai nghiệm $$x_1, x_2$$ ($$x_1 < x_2$$). Tính giá trị của biểu thức:*

$$A = 3x_1 + 5.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 9$$, $$x_1 x_2 = 1$$.

ii) $$x_1 - x_2 = -\sqrt{(x_1 - x_2)^2} = -\sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = -\sqrt{77}$$ (do $$x_1 < x_2$$). Khi đó, ta có:

$$\begin{aligned}
A &= 3x_1 + 5 = 3x_1 + x_2 - x_2 + 5 \\
&= (x_1 + x_2) + 2x_1 - x_2 + 5 = 2x_1 - x_2 + 14 \\
&= \frac{1}{2}(x_1 + x_2) + \frac{3}{2}(x_1 - x_2) + 14 = \frac{37}{2} - \frac{3\sqrt{77}}{2}.
\end{aligned}$$

**Lời bình.** Trong biểu thức $$A$$ chỉ chứa một nghiệm ($$x_1$$) của phương trình, do đó để tính được giá trị của $$A$$ mà không phải tìm nghiệm trực tiếp thì ta cần làm xuất hiện thêm nghiệm còn lại ($$x_2$$) bằng cách thêm $$x_2$$ và bớt $$x_2$$.

**Thí dụ 4.** *Cho phương trình $$x^2 - 4x - 9 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ ($$x_1 < x_2$$). Không giải phương trình, tính giá trị của biểu thức:*

$$A = \sqrt{x_1 + 20}.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 4$$, $$x_1 x_2 = -9$$.

ii) $$x_1 - x_2 = -\sqrt{(x_1 - x_2)^2} = -\sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = -2\sqrt{13}$$ (do $$x_1 < x_2$$). Khi đó, ta có:

$$\begin{aligned}
A &= \sqrt{x_1 + 20} = \sqrt{x_1 + 5 \times 4} = \sqrt{x_1 + 5(x_1 + x_2)} \\
&= \sqrt{6x_1 + 5x_2} = \sqrt{\frac{11}{2}(x_1 + x_2) + \frac{1}{2}(x_1 - x_2)} = \sqrt{22 - \sqrt{13}}.
\end{aligned}$$

**Lời bình.** Trong biểu thức $$A$$ chỉ chứa một nghiệm ($$x_1$$) của phương trình, do đó để tính được giá trị của $$A$$ mà không phải tìm nghiệm trực tiếp thì ta cần làm xuất hiện thêm nghiệm còn lại ($$x_2$$) bằng cách phân tích $$20 = 5 \cdot 4$$ sau đó thay $$4$$ bởi $$x_1 + x_2$$.

**Lưu ý.** Trong biểu thức $$A$$ ở trên chúng ta không thực hiện việc thêm $$x_2$$ và bớt $$x_2$$. Vì nếu làm như vậy, chúng ta lại thu được biểu thức chỉ chứa nghiệm $$x_2$$.

**Thí dụ 5.** *Cho phương trình $$x^2 - 4x + 2 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ ($$x_1 > x_2$$). Không giải phương trình, tính giá trị của biểu thức:*

$$A = \sqrt{x_1 + 6} + \sqrt{x_2 + 7}.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 4$$, $$x_1 x_2 = 2$$.

ii) $$x_1 - x_2 = \sqrt{(x_1 - x_2)^2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 2\sqrt{2}$$ (do $$x_1 > x_2$$). Do đó, ta có:

$$\begin{aligned}
A &= \sqrt{x_1 + 6} + \sqrt{x_2 + 7} = \sqrt{x_1 + \frac{3}{2} \cdot 4} + \sqrt{x_2 + \frac{7}{4} \cdot 4} \\
&= \sqrt{x_1 + \frac{3}{2}(x_1 + x_2)} + \sqrt{x_2 + \frac{7}{4}(x_1 + x_2)} \\
&= \sqrt{\frac{5}{2}x_1 + \frac{3}{2}x_2} + \sqrt{\frac{7}{4}x_1 + \frac{11}{4}x_2} \\
&= \sqrt{2(x_1 + x_2) + \frac{1}{2}(x_1 - x_2)} + \sqrt{\frac{9}{4}(x_1 + x_2) - \frac{1}{2}(x_1 - x_2)} \\
&= \sqrt{8 + \sqrt{2}} + \sqrt{9 - \sqrt{2}}.
\end{aligned}$$

*(Ghi chú: trong bản in gốc, căn thứ hai viết nhầm $$x_2$$ thành $$x_1$$ ở bước trung gian, dẫn tới kết quả $$\sqrt{8+\sqrt{2}}+\sqrt{9+\sqrt{2}}$$).*

**Lời bình.** Để tính $$A$$ chúng ta cũng có thể bình phương hai vế rồi giải theo phương pháp 1, song phải rút gọn căn thức mới ra kết quả như trên. Do đó, việc lựa chọn phương pháp để tính cũng rất cần thiết đối với bài toán này.

## Phương pháp 3. Sử dụng trung bình cộng của các biểu thức tương đương

Trong một số trường hợp, biểu thức cần tính chỉ phụ thuộc vào một nghiệm của phương trình (chẳng hạn $$x_1$$), nên việc áp dụng trực tiếp định lý Viète không mang lại hiệu quả rõ rệt. Để khắc phục, ta có thể khai thác mối quan hệ giữa hai nghiệm bằng cách xây dựng một biểu thức tương đương khác phụ thuộc vào nghiệm còn lại (chẳng hạn $$x_2$$), rồi lấy trung bình cộng của hai biểu thức này. Khi đó, biểu thức thu được thường sẽ chứa các đại lượng đối xứng hoặc các tổ hợp đơn giản giữa $$x_1$$ và $$x_2$$, giúp dễ dàng biểu diễn thông qua tổng và hiệu hai nghiệm, từ đó tính toán hiệu quả hơn mà không cần giải phương trình.

**Thí dụ 6.** *Cho phương trình $$x^2 - 10x + 5 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ ($$x_1 > x_2$$). Không giải phương trình, tính giá trị của biểu thức: $$A = 3x_1 + 5$$.*

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 10$$, $$x_1 x_2 = 5$$.

ii) $$x_1 - x_2 = \sqrt{(x_1 - x_2)^2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 4\sqrt{5}$$ (do $$x_1 > x_2$$).

Do đó, ta có: $$A = 3x_1 + 5 = 3(10 - x_2) + 5 = 35 - 3x_2$$.

Suy ra:

$$A = \frac{A + A}{2} = \frac{3x_1 + 5 + 35 - 3x_2}{2} = \frac{40 + 3(x_1 - x_2)}{2} = \frac{40 + 12\sqrt{5}}{2} = 20 + 6\sqrt{5}.$$

**Thí dụ 7.** *Cho phương trình $$x^2 - 6x + 1 = 0$$ có hai nghiệm $$x_1, x_2$$ ($$x_1 > x_2$$). Không giải phương trình, tính giá trị của biểu thức $$A = \sqrt{x_1 + 2}$$.*

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 6$$, $$x_1 x_2 = 1$$.

ii) $$x_1 - x_2 = \sqrt{(x_1 - x_2)^2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 4\sqrt{2}$$ (do $$x_1 > x_2$$).

Do đó, ta có: $$A = \sqrt{x_1 + 2} = \sqrt{6 - x_2 + 2} = \sqrt{8 - x_2}$$.

Suy ra:

$$A^2 = \frac{A^2 + A^2}{2} = \frac{x_1 + 2 + 8 - x_2}{2} = \frac{10 + (x_1 - x_2)}{2} = \frac{10 + 4\sqrt{2}}{2} = 5 + 2\sqrt{2}.$$

Vì vậy, ta có: $$A = \sqrt{A^2} = \sqrt{5 + 2\sqrt{2}}$$.

## Phương pháp 4. Thêm bớt một phương trình bậc hai

Phương pháp này dựa trên việc "sử dụng lại chính phương trình bậc hai đã cho" để xây dựng hoặc thay thế các biểu thức chứa $$x_1$$ hoặc $$x_2$$. Từ phương trình gốc $$ax^2 + bx + c = 0$$ ta có thể suy ra các hệ thức như $$ax_1^2 + bx_1 + c = 0$$, hoặc biến đổi lại để biểu diễn các biểu thức bậc hai, bậc bốn, ... chứa $$x_1, x_2$$ thông qua phương trình gốc.

Kỹ thuật này thường được sử dụng khi biểu thức cần tính có chứa $$x_1^2, x_1^4$$, hoặc các tổ hợp như $$ax_1^2 + bx_1$$, vốn có thể thay thế trực tiếp bằng $$-c$$, hoặc các tổ hợp tương tự. Đây là cách khai thác ngược từ điều kiện bài toán, giúp giảm thiểu việc tính toán phức tạp và tránh phải tìm nghiệm cụ thể.

**Thí dụ 8 (Đề thi tuyển sinh lớp 10 THPT năm 2025 – Nghệ An).** *Cho phương trình $$x^2 - 3x + 1 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, tính giá trị của biểu thức:*

$$P = \frac{\lvert 7x_2 - 3x_1^2 \rvert}{x_1^2 + x_2^2 + x_1 x_2}.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 3$$, $$x_1 x_2 = 1$$.

ii) $$\lvert x_1 - x_2 \rvert = \sqrt{(x_1 - x_2)^2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = \sqrt{5}$$.

iii) $$x_1^2 - 3x_1 + 1 = 0$$.

Khi đó, ta có:

$$\begin{aligned}
P &= \frac{\lvert 7x_2 - 3x_1^2 \rvert}{x_1^2 + x_2^2 + x_1 x_2} = \frac{\lvert 7x_2 - 3(x_1^2 - 3x_1 + 1) - 9x_1 + 3 \rvert}{(x_1 + x_2)^2 - x_1 x_2} \\
&= \frac{\lvert 7x_2 - 9x_1 + 3 \rvert}{9 - 1} = \frac{\lvert 7x_2 - 9x_1 + x_1 + x_2 \rvert}{8} = \frac{8\lvert x_1 - x_2 \rvert}{8} = \frac{8\sqrt{5}}{8} = \sqrt{5}.
\end{aligned}$$

**Thí dụ 9.** *Cho phương trình $$x^2 - 5x + 1 = 0$$ có hai nghiệm $$x_1, x_2$$ là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức $$A = \sqrt{2x_1^2 - x_1 + 5} + x_2 + 1$$.*

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 5$$, $$x_1 x_2 = 1 \Rightarrow x_1, x_2 > 0$$.

ii) $$x_1^2 - 5x_1 + 1 = 0$$.

Khi đó, ta có:

$$\begin{aligned}
A &= \sqrt{2x_1^2 - x_1 + 5} + x_2 + 1 = \sqrt{x_1^2 - 5x_1 + 1 + x_1^2 + 4x_1 + 4} + x_2 + 1 \\
&= \sqrt{(x_1 + 2)^2} + x_2 + 1 = \lvert x_1 + 2 \rvert + x_2 + 1 = x_1 + x_2 + 3 = 8 \quad (\text{do } x_1, x_2 > 0).
\end{aligned}$$

**Thí dụ 10.** *Cho phương trình $$2x^2 - 7x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ ($$x_1 > x_2$$). Không giải phương trình, tính giá trị của biểu thức:*

$$A = \sqrt{3x_1^2 + x_1 + 15} - \lvert x_2 - 2021 \rvert.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = \frac{7}{2}$$, $$x_1 x_2 = -\frac{1}{2} \Rightarrow x_1 > 0 > x_2$$.

ii) $$2x_1^2 - 7x_1 - 1 = 0$$.

Khi đó, ta có:

$$\begin{aligned}
A &= \sqrt{3x_1^2 + x_1 + 15} - \lvert x_2 - 2021 \rvert \\
&= \sqrt{2x_1^2 - 7x_1 - 1 + x_1^2 + 8x_1 + 16} - \lvert x_2 - 2021 \rvert \\
&= \sqrt{x_1^2 + 8x_1 + 16} - \lvert x_2 - 2021 \rvert = \lvert x_1 + 4 \rvert - \lvert x_2 - 2021 \rvert \\
&= x_1 + 4 + x_2 - 2021 = x_1 + x_2 - 2017 = \frac{7}{2} - 2017 = -\frac{4027}{2}.
\end{aligned}$$

**Thí dụ 11.** *Cho phương trình $$x^2 - 4x + 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, tính giá trị của biểu thức:*

$$A = \sqrt{2x_1^4 + 8x_1 + 9} - 7x_1.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 4$$, $$x_1 x_2 = 1 \Rightarrow x_1, x_2 > 0$$.

ii) $$\lvert x_1 - x_2 \rvert = \sqrt{(x_1 - x_2)^2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 2\sqrt{3}$$.

iii) $$x_1^2 - 4x_1 + 1 = 0$$.

Khi đó, ta có:

$$\begin{aligned}
A &= \sqrt{2x_1^4 + 8x_1 + 9} - 7x_1 \\
&= \sqrt{2(x_1^2 - 4x_1 + 1 + 4x_1 - 1)^2 + 8x_1 + 9} - 7x_1 \\
&= \sqrt{2(4x_1 - 1)^2 + 8x_1 + 9} - 7x_1 = \sqrt{32x_1^2 - 8x_1 + 11} - 7x_1 \\
&= \sqrt{7(x_1^2 - 4x_1 + 1) + 25x_1^2 + 20x_1 + 4} - 7x_1 \\
&= \sqrt{(5x_1 + 2)^2} - 7x_1 = \lvert 5x_1 + 2 \rvert - 7x_1 \\
&= 5x_1 + 2 - 7x_1 = 2 - 2x_1 = 2 - 2(4 - x_2) = 2x_2 - 6.
\end{aligned}$$

Suy ra $$A = \frac{A + A}{2} = \frac{2 - 2x_1 + 2x_2 - 6}{2} = (x_2 - x_1) - 2$$.

i) Nếu $$x_1 > x_2$$ thì $$x_1 - x_2 = 2\sqrt{3} \Rightarrow A = -2\sqrt{3} - 2$$.

ii) Nếu $$x_1 < x_2$$ thì $$x_1 - x_2 = -2\sqrt{3} \Rightarrow A = 2\sqrt{3} - 2$$.

**Thí dụ 12 (Đề thi tuyển sinh vào lớp 10 THPT – Lào Cai).** *Cho phương trình $$x^2 - 5x + 2 = 0$$ có hai nghiệm là $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị của biểu thức:*

$$A = \sqrt{16x_1^2 + 8x_1 x_2 + 5x_2 - 2} + 3x_2.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 5$$, $$x_1 x_2 = 2 \Rightarrow x_1, x_2 > 0$$.

ii) $$x_1^2 - 5x_1 + 2 = 0$$ và $$x_2^2 - 5x_2 + 2 = 0$$.

Khi đó, ta có:

$$\begin{aligned}
A &= \sqrt{16x_1^2 + 8x_1 x_2 + 5x_2 - 2} + 3x_2 \\
&= \sqrt{16x_1^2 + 8x_1 x_2 - (x_2^2 - 5x_2 + 2) + x_2^2} + 3x_2 \\
&= \sqrt{16x_1^2 + 8x_1 x_2 + x_2^2} + 3x_2 = \sqrt{(4x_1 + x_2)^2} + 3x_2 \\
&= \lvert 4x_1 + x_2 \rvert + 3x_2 = 4(x_1 + x_2) = 20.
\end{aligned}$$

**Thí dụ 13 (Đề thi tuyển sinh vào lớp 10 THPT – Hà Nam).** *Cho phương trình $$x^2 - 7x + 2 = 0$$.*

*a) Chứng minh phương trình đã cho có hai nghiệm phân biệt $$x_1, x_2$$.*

*b) Không giải phương trình, hãy tính giá trị của biểu thức $$T = \sqrt{x_1^2 + 2x_1 + 1} + \sqrt{2x_2^2 - x_2 + 11}$$.*

**Lời giải.**

a) Ta có $$\Delta = (-7)^2 - 4 \times 1 \times 2 = 41 > 0$$ nên phương trình có hai nghiệm phân biệt $$x_1, x_2$$.

b) Vì phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 7$$, $$x_1 x_2 = 2 \Rightarrow x_1, x_2 > 0$$.

ii) $$x_1^2 - 7x_1 + 2 = 0$$ và $$x_2^2 - 7x_2 + 2 = 0$$.

Khi đó, ta có:

$$\begin{aligned}
T &= \sqrt{x_1^2 + 2x_1 + 1} + \sqrt{2x_2^2 - x_2 + 11} \\
&= \sqrt{(x_1 + 1)^2} + \sqrt{x_2^2 - 7x_2 + 2 + x_2^2 + 6x_2 + 9} \\
&= \lvert x_1 + 1 \rvert + \sqrt{x_2^2 + 6x_2 + 9} = x_1 + 1 + \sqrt{(x_2 + 3)^2} \\
&= x_1 + 1 + \lvert x_2 + 3 \rvert = (x_1 + x_2) + 4 = 11.
\end{aligned}$$

**Thí dụ 14 (Đề thi tuyển sinh vào lớp 10 THPT – Hải Dương).** *Cho phương trình $$2x^2 - 10x + 3 = 0$$ có hai nghiệm $$x_1, x_2$$ với $$x_1 > x_2$$. Không giải phương trình, tính giá trị của biểu thức:*

$$T = \frac{\sqrt{24x_1 - 5} + 2x_2 + 2026}{25 - 2x_1 - 8x_2}.$$

**Lời giải.** Do phương trình có hai nghiệm phân biệt $$x_1, x_2$$ nên ta có:

i) $$x_1 + x_2 = 5$$, $$x_1 x_2 = \frac{3}{2} \Rightarrow x_1, x_2 > 0$$.

ii) $$x_1 - x_2 = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = \sqrt{19}$$.

iii) $$2x_1^2 - 10x_1 + 3 = 0$$ và $$2x_2^2 - 10x_2 + 3 = 0$$.

Do đó, ta có:

$$\begin{aligned}
T &= \frac{\sqrt{24x_1 - 5} + 2x_2 + 2026}{25 - 2x_1 - 8x_2} = \frac{\sqrt{20x_1 + 4x_1 - 5} + 2x_2 + 2026}{25 - 2x_1 - 8x_2} \\
&= \frac{\sqrt{-2(2x_1^2 - 10x_1 + 3) + 4x_1^2 + 4x_1 + 1} + 2x_2 + 2026}{25 - 2x_1 - 8x_2} \\
&= \frac{\sqrt{4x_1^2 + 4x_1 + 1} + 2x_2 + 2026}{25 - 2x_1 - 8x_2} = \frac{\lvert 2x_1 + 1 \rvert + 2x_2 + 2026}{25 - 2x_1 - 8x_2} \\
&= \frac{2(x_1 + x_2) + 2027}{25 - 2x_1 - 8x_2} = \frac{2037}{25 - 5(x_1 + x_2) + 3(x_1 - x_2)} \\
&= \frac{2037}{25 - 25 + 3\sqrt{19}} = \frac{2037}{3\sqrt{19}}.
\end{aligned}$$

**Lời bình.** Chúng ta cũng có thể tính $$T$$ trong thí dụ 14 bằng cách sử dụng kết hợp phương pháp 1, 2 như sau:

$$\begin{aligned}
T &= \frac{\sqrt{24x_1 - 5} + 2x_2 + 2026}{25 - 2x_1 - 8x_2} = \frac{\sqrt{24x_1 - (x_1 + x_2)} + 2x_2 + x_1 - x_1 + 2026}{25 - 2x_1 - 8x_2} \\
&= \frac{\sqrt{23x_1 - x_2} + (x_1 + x_2) + x_2 - x_1 + 2026}{25 - 2x_1 - 8x_2} \\
&= \frac{\sqrt{11(x_1 + x_2) + 12(x_1 - x_2)} - \sqrt{19} + 2031}{25 - 5(x_1 + x_2) + 3(x_1 - x_2)} \\
&= \frac{\sqrt{55 + 12\sqrt{19}} - \sqrt{19} + 2031}{25 - 25 + 3\sqrt{19}} = \frac{\sqrt{(6 + \sqrt{19})^2} - \sqrt{19} + 2031}{25 - 25 + 3\sqrt{19}} \\
&= \frac{6 + \sqrt{19} - \sqrt{19} + 2031}{3\sqrt{19}} = \frac{2037}{3\sqrt{19}}.
\end{aligned}$$

## Một số bài tập tự luyện

**Bài 1.** Cho phương trình $$5x^2 - 7x + 1 = 0$$. Gọi $$x_1, x_2$$ là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức:

$$M = \left(x_1 - \frac{7}{5}\right)x_1 + \frac{1}{25x_2^2} + x_2^2.$$

**Bài 2.** Cho phương trình $$x^2 - 5x + 3 = 0$$. Gọi $$x_1, x_2$$ ($$x_1 > x_2$$) là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức: $$T = \sqrt{2x_1^2 + x_1 + 12} + 3x_2 + 2025$$.

**Bài 3.** Cho phương trình $$x^2 - 12x + 4 = 0$$. Gọi $$x_1, x_2$$ ($$x_1 > x_2$$) là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức: $$T = \frac{\lvert x_1 \rvert + 2\lvert x_2 \rvert}{2x_1^2 + 25x_2 - 4}$$.

**Bài 4.** Cho phương trình $$x^2 - 7x + 5 = 0$$. Gọi $$x_1, x_2$$ ($$x_1 > x_2$$) là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức: $$T = \sqrt{2x_1 + 1} + \sqrt{3x_1 + 2}$$.

**Bài 5.** Cho phương trình $$x^2 - 8x + 2 = 0$$. Gọi $$x_1, x_2$$ ($$x_1 > x_2$$) là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức: $$T = \frac{\sqrt{10x_1 - 1} + 3x_2 + 2025}{8 - 4x_1 + 2x_2}$$.

**Bài 6.** Cho phương trình $$x^2 - 7x + 5 = 0$$. Gọi $$x_1, x_2$$ ($$x_1 > x_2$$) là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức: $$T = \frac{x_1 + 2}{x_1 + 3} + \frac{x_2 + 3}{x_2 + 2}$$.

**Bài 7.** Cho phương trình $$x^2 - 7x + 5 = 0$$. Gọi $$x_1, x_2$$ ($$x_1 > x_2$$) là hai nghiệm của phương trình. Không giải phương trình, hãy tính giá trị của biểu thức: $$T = \frac{x_1 + 2}{x_2 + 3} + \frac{x_2 + 3}{x_1 + 2}$$.
