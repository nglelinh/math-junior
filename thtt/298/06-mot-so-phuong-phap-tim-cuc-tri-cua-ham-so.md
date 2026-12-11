---
layout: thtt_article
title: "Một số phương pháp tìm cực trị của hàm số"
slug: "06-mot-so-phuong-phap-tim-cuc-tri-cua-ham-so"
section: "Chuẩn bị thi vào đại học"
author: "Đặng Thanh Hải (GV HV Phòng không – Không quân Sơn Tây)"
issue: 298
month: "04"
year: 2002
magazine_pages: "9–10, tiếp tr. 8"
pages: "8–10"
lang: vi
permalink: /thtt/298/06-mot-so-phuong-phap-tim-cuc-tri-cua-ham-so/
---

Bài toán tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của một hàm số hay một biểu thức nào đó thường được đề cập trong các kì thi tuyển sinh vào các trường Đại học, Cao đẳng, Trung học chuyên nghiệp. Ở bài viết này xin giới thiệu với các bạn một vài phương pháp (PP) thông dụng để giải loại toán trên trong các đợt thi tuyển vào các trường vài năm gần đây. Trước hết chúng ta nhắc lại:

*Số $m$ và $M$ theo thứ tự được gọi là GTNN và GTLN của hàm $y = f(x)$ xác định trên tập $D \subseteq \mathbb{R}$ nếu $m \le f(x) \le M$ và tồn tại $x_0, x_1 \in D$ sao cho $f(x_0) = m$; $f(x_1) = M$.*

Dưới đây chúng tôi đưa ra ba phương pháp thường dùng để đánh giá các bất đẳng thức (BĐT): $m \le f(x) \le M$, một công việc rất quan trọng để tìm GTLN, GTNN của hàm $y = f(x)$ trên miền xác định của hàm số đó.

## PP1: Phương pháp ước lượng giá trị hàm số

Phương pháp này chủ yếu sử dụng các bất đẳng thức quen thuộc (Cô-si, Bu-nhi-a-cốp-xki, ...) hoặc các BĐT cơ bản để ước lượng giá trị của hàm $y = f(x)$; từ đó sử dụng định nghĩa của GTNN, GTLN suy ra kết quả cần tìm.

**Ví dụ 1.** *Tìm GTLN của hàm số $f(x) = \dfrac{x}{2} + \sin^2 x$ trên $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$.*
*(Đề thi ĐH Kinh tế quốc dân – 2000)*

**Lời giải.** Bài toán đặt ra là tìm GTLN của một hàm phức tạp, việc khảo sát hàm số đó trên $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$ khá khó khăn, ta nghĩ tới việc ước lượng giá trị của hàm $f(x)$ trên $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$. Nhận thấy rằng với mọi $x \in \left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$ có $\dfrac{x}{2} \le \dfrac{\pi}{4}$ và $\sin^2 x \le 1$. Từ đó $f(x) = \dfrac{x}{2} + \sin^2 x \le \dfrac{\pi}{4} + 1$. Dấu đẳng thức xảy ra $\iff \begin{cases} \dfrac{x}{2} = \dfrac{\pi}{4} \\ \sin^2 x = 1 \end{cases} \iff x = \dfrac{\pi}{2}$.
Do đó $\max\limits_{x \in [-\pi/2, \pi/2]} f(x) = \dfrac{\pi}{4} + 1$, đạt được khi $x = \dfrac{\pi}{2}$.

**Ví dụ 2.** *Cho hàm số $y = x + 1 + \dfrac{1}{x - 1}$. Tìm những điểm trên đồ thị hàm số có hoành độ lớn hơn $1$ sao cho tiếp tuyến tại điểm đó tạo với hai đường tiệm cận một tam giác có chu vi nhỏ nhất.*
*(Đề thi ĐHQG Hà Nội, khối A – 2000)*

**Lời giải.** Đồ thị $(C)$ của hàm số có tiệm cận đứng $x = 1$, tiệm cận xiên $y = x + 1$.
Giả sử $M\!\left(1 + a, 2 + a + \dfrac{1}{a}\right)$ ($a > 0$) là điểm thỏa mãn điều kiện bài toán. Phương trình tiếp tuyến với đồ thị $(C)$ tại $M$ có dạng:
$$(D) \quad y = \frac{a^2 - 1}{a^2}(x - 1 - a) + 2 + a + \frac{1}{a}.$$
Gọi $E$ là giao điểm của hai tiệm cận, $A, B$ là các giao điểm của $(D)$ với các tiệm cận đó. Khi đó $E(1, 2)$, $A\!\left(1, 2 + \dfrac{2}{a}\right)$, $B(1 + 2a, 2 + 2a)$.
Suy ra
$$P = EA + EB + AB = \frac{2}{a} + 2\sqrt{2}\,a + \sqrt{8a^2 + \frac{4}{a^2} - 8}.$$
Áp dụng BĐT Cô-si cho các số dương ta được
$$P \ge 2\sqrt{4\sqrt{2}} + \sqrt{2\sqrt{32} - 8} \quad \text{hay} \quad P \ge 4\sqrt[4]{2} + \sqrt{8(\sqrt{2} - 1)}.$$
Dấu đẳng thức xảy ra $\iff \begin{cases} \dfrac{2}{a} = 2\sqrt{2}\,a \\ 8a^2 = \dfrac{4}{a^2} \end{cases} \iff a = \dfrac{1}{\sqrt[4]{2}}$.
Tóm lại, chỉ có duy nhất điểm $M$ thỏa mãn điều kiện bài toán đó là $M\!\left(1 + \dfrac{1}{\sqrt[4]{2}}, 2 + \sqrt[4]{2} + \dfrac{1}{\sqrt[4]{2}}\right)$ và $\min P = 4\sqrt[4]{2} + \sqrt{8(\sqrt{2} - 1)}$.

## PP2: Phương pháp xác định miền giá trị

Cho hàm $y = f(x)$ xác định trên tập $X \subseteq \mathbb{R}$. Để tìm GTLN, GTNN của hàm $y = f(x)$ ta tìm miền giá trị của hàm $y$, tức là tìm điều kiện của tham số $y$ để phương trình $y = f(x)$ (ẩn $x$) có nghiệm trên tập $X$.

**Ví dụ 3.** *Tìm GTNN, GTLN của hàm số $y = 3\sin^2 x + 6\sin x\cos x - 5\cos^2 x + \sqrt{2}\sin\!\left(2x + \dfrac{\pi}{4}\right) + 2$.*
*(Đề thi tuyển khối sĩ quan cấp phân đội)*

**Lời giải.** Trước trên ta làm đơn giản hóa hàm $y$:
$$y = \frac{3}{2}(1 - \cos 2x) + 3\sin 2x - \frac{5}{2}(1 + \cos 2x) + \cos 2x + \sin 2x + 2 = 4\sin 2x - 4\cos 2x + 1.$$
Tập xác định của $y$ là $\mathbb{R}$. Ta tìm $y$ để phương trình (ẩn $x$): $4\sin 2x - 4\cos 2x + (1 - y) = 0$ $(1)$ có nghiệm.
PT $(1)$ có nghiệm khi và chỉ khi
$$16 + 16 \ge (y - 1)^2 \iff y^2 - 2y - 31 \le 0 \iff 1 - 4\sqrt{2} \le y \le 1 + 4\sqrt{2}.$$
Vậy $\max y = 1 + 4\sqrt{2}$, $\min y = 1 - 4\sqrt{2}$.

## PP3: Phương pháp xét chiều biến thiên

Sử dụng công cụ đạo hàm, thiết lập bảng biến thiên của hàm $y = f(x)$ trên tập xác định của nó, từ đó suy ra GTLN, GTNN của hàm số đó.

**Ví dụ 4.** *Tìm GTLN, GTNN của hàm số $y = 2\sin^8 x + \cos^4 2x$.*
*(Đề thi ĐH Tài chính Kế toán – 2000)*

**Lời giải.** Đặt $t = \cos 2x$ ($-1 \le t \le 1$), hàm $y$ trở thành
$$f(t) = 2\left(\frac{1 - t}{2}\right)^4 + t^4, \quad t \in [-1, 1] = D.$$
Ta có $f'(t) = 4\left[t^3 - \left(\dfrac{1 - t}{2}\right)^3\right]$; $f'(t) = 0 \iff t = \dfrac{1}{3}$.
Lập bảng biến thiên của hàm $f(t)$ trên $[-1, 1]$:
- Trên $\left[-1, \dfrac{1}{3}\right)$: $f'(t) < 0$, $f(t)$ giảm từ $f(-1) = 3$ xuống $f\!\left(\dfrac{1}{3}\right) = \dfrac{1}{27}$.
- Trên $\left(\dfrac{1}{3}, 1\right]$: $f'(t) > 0$, $f(t)$ tăng từ $\dfrac{1}{27}$ lên $f(1) = 1$.

Từ bảng biến thiên ta có:
- $\max_D y = 3 \iff \cos 2x = -1 \iff x = \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$).
- $\min_D y = \dfrac{1}{27} \iff \cos 2x = \dfrac{1}{3}$.

## Bài tập

Xin mời các bạn tiếp tục rèn luyện theo các phương pháp trên qua các bài tập sau:

**Bài 1.** Tùy theo giá trị của $m$, hãy tìm GTNN của biểu thức $A = (x - 2y + 1)^2 + (2x + my + 5)^2$. *(Đề thi ĐH Giao thông vận tải 2000)*
*HD:* Giải, biện luận hệ PT $\begin{cases} x - 2y + 1 = 0 \\ 2x + my + 5 = 0. \end{cases}$

**Bài 2.** Tìm GTNN, GTLN của hàm số $y = \sin^6 x + \cos^6 x + a\sin x\cos x$. *(Đề thi ĐH Thương mại)*

**Bài 3.** Xác định dạng của $\triangle ABC$ sao cho biểu thức
$$P = \frac{\sqrt[3]{\sin A} + \sqrt[3]{\sin B} + \sqrt[3]{\sin C}}{\sqrt[3]{\cos\dfrac{A}{2}} + \sqrt[3]{\cos\dfrac{B}{2}} + \sqrt[3]{\cos\dfrac{C}{2}}}$$
đạt GTLN. *(Đề thi ĐH Bách Khoa, Hà Nội 2000)*
*HD:* Sử dụng BĐT $\dfrac{a^3 + b^3}{2} \ge \left(\dfrac{a + b}{2}\right)^3$ nếu $a + b \ge 0$.

**Bài 4.** Khai triển đa thức $P(x) = (1 + 2x)^{12}$ thành dạng $a_0 + a_1 x + a_2 x^2 + \dots + a_{12} x^{12}$. Tìm $\max(a_0, a_1, \dots, a_{12})$. *(Đề thi HV Kĩ thuật quân sự 2000)*
*ĐS:* $\max(a_0, a_1, \dots, a_{12}) = a_8 = C_{12}^8 \cdot 2^8 = 126720$.
