---
layout: thtt_article
title: "Về cách giải đề thi tuyển sinh đại học môn Toán năm 2005 (Tiếp theo kì trước)"
slug: "05-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-nam-2005"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 338
month: "08"
year: 2005
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/338/05-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-nam-2005/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/photos/banner-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

**LTS.** *Trên tạp chí THTT số 337, tháng 7.2005 đã trình bày đáp án và những bình luận cho câu IV, V khối A, Đề thi tuyển sinh Đại học 2005. Trong bài báo này chúng tôi giới thiệu tiếp đáp án và lời bình của một số câu khối A, B, D trong các kì thi tuyển sinh Đại học vừa qua của thầy giáo Nguyễn Anh Dũng. Đồng thời giới thiệu các bài viết khai thác sâu thêm đối với câu III khối A của thầy giáo Lê Quốc Hán và câu IV.2 khối A của thầy giáo Trần Mạnh Hưng.*

## Các bài toán về hàm số

### Câu I.2 Khối A

*Gọi $(C_m)$ là đồ thị hàm số $y = mx + \dfrac{1}{x}$ $(*)$ ($m$ là tham số). Tìm $m$ để hàm số $(*)$ có cực trị và khoảng cách từ điểm cực tiểu của $(C_m)$ đến tiệm cận xiên của $(C_m)$ bằng $\dfrac{1}{\sqrt{2}}$.*

**Hướng dẫn giải.** Ta có $y' = m - \dfrac{1}{x^2}$; $y' = 0 \Leftrightarrow \dfrac{1}{x^2} = m > 0 \Leftrightarrow x = \pm \dfrac{1}{\sqrt{m}}$.

Xét dấu $y'$, tìm được tọa độ điểm cực tiểu $T\left(\dfrac{1}{\sqrt{m}};\ 2\sqrt{m}\right)$. Đồ thị có tiệm cận xiên $y = mx$. Khoảng cách từ điểm $T$ đến tiệm cận xiên bằng $\dfrac{\sqrt{m}}{\sqrt{m^2 + 1}}$. Từ giả thiết ta có:

$$\frac{\sqrt{m}}{\sqrt{m^2 + 1}} = \frac{1}{\sqrt{2}} \Leftrightarrow m^2 - 2m + 1 = 0 \Leftrightarrow m = 1.$$

*Lưu ý.* Khoảng cách từ điểm $A(x_0; y_0)$ đến đường thẳng $y = ax + b$ $(\Delta)$ được tính bởi công thức $d(A, \Delta) = \dfrac{|ax_0 - y_0 + b|}{\sqrt{a^2 + 1}}$.

**Bài luyện tập.** Cho hàm số $y = \dfrac{x^2 - 3x + 4}{x - 1}$. Chứng minh rằng tích các khoảng cách từ điểm $M$ bất kì trên đồ thị đến hai đường tiệm cận của đồ thị có giá trị không phụ thuộc vị trí của điểm $M$.

### Câu I.2 Khối B

*Gọi $(C_m)$ là đồ thị của hàm số $y = \dfrac{x^2 + (m + 1)x + m + 1}{x + 1}$. Chứng minh rằng với tham số $m$ bất kì, đồ thị $(C_m)$ luôn có điểm cực đại, điểm cực tiểu và khoảng cách giữa hai điểm đó bằng $\sqrt{20}$.*

**Hướng dẫn giải.** Ta có $y = x + m + \dfrac{1}{x + 1}$, suy ra $y' = 1 - \dfrac{1}{(x + 1)^2}$; $y' = 0 \Leftrightarrow x = -2,\ x = 0$.

Xét dấu $y'$ tìm được điểm cực đại $Đ(-2; m - 3)$ và cực tiểu $T(0; m + 1)$, suy ra $ĐT = \sqrt{2^2 + 4^2} = \sqrt{20}$.

*Lưu ý.* Hàm số phân thức $y = \dfrac{u}{v}$ có $y' = \dfrac{u'v - v'u}{v^2}$. Khi $y' = 0$ thì $u'v = v'u$ dẫn đến $\dfrac{u}{v} = \dfrac{u'}{v'}$. Do đó nếu hàm số $y = \dfrac{ax^2 + bx + c}{a'x + b'}$ có điểm cực trị tại $(x_0; y_0)$ thì $y_0 = \dfrac{u(x_0)}{v(x_0)} = \dfrac{u'(x_0)}{v'(x_0)} = \dfrac{2ax_0}{a'} + \dfrac{b}{a'}$. Từ đó suy ra PT đường thẳng đi qua hai điểm cực đại, cực tiểu của đồ thị là $y = \dfrac{2ax}{a'} + \dfrac{b}{a'}$.

**Bài luyện tập.** Cho hàm số $y = \dfrac{x^2 + (3m + 2)x + 2m - 1}{x - 1}$. Tìm $m$ để hàm số có cực trị và đường thẳng đi qua hai điểm cực đại, cực tiểu tạo với hai trục tọa độ một tam giác có diện tích bằng $2$.

### Câu I.2 Khối D

*Gọi $(C_m)$ là đồ thị của hàm số $y = \dfrac{1}{3}x^3 - \dfrac{m}{2}x^2 + \dfrac{1}{3}$. Gọi $M$ là điểm thuộc $(C_m)$ có hoành độ bằng $-1$. Tìm $m$ để tiếp tuyến của $(C_m)$ tại điểm $M$ song song với đường thẳng $5x - y = 0$.*

**Hướng dẫn giải.** Ta có $y' = x^2 - mx$. PT tiếp tuyến tại điểm $x = -1$ là $y = (m + 1)x + \dfrac{m + 2}{2}$.

Tiếp tuyến song song với đường thẳng $y = 5x$ khi $\begin{cases} m + 1 = 5 \\ m + 2 \ne 0 \end{cases} \Leftrightarrow m = 4$.

*Lưu ý.* Nếu bạn cho rằng tiếp tuyến tại $x = -1$ song song với đường thẳng $5x - y = 0$ chỉ cần điều kiện $y'(-1) = 5$ thì bạn sẽ bị mất điểm vì thiếu điều kiện $m + 2 \ne 0$. Đôi khi nếu thiếu điều kiện hệ số tự do khác không thì tiếp tuyến trùng với đường thẳng đã cho.

**Bài luyện tập.** Cho hàm số $y = x^3 - 3x^2 + 4x + 1$. Tìm $a$ để đồ thị có hai tiếp tuyến song song với đường thẳng $y = ax$. Giả sử $M, N$ là các điểm tiếp xúc. Hãy chứng minh rằng trung điểm của đoạn thẳng $MN$ cố định (khi $a$ thay đổi).

## Các bài toán về phương trình lượng giác

### Câu II.2 Khối A

*Giải phương trình $\cos^2 3x \cdot \cos 2x - \cos^2 x = 0$.*

**Hướng dẫn giải.** PT tương đương với:

$$\frac{1 + \cos 6x}{2}\cdot\cos 2x - \frac{1 + \cos 2x}{2} = 0.$$

Thay $\cos 6x = 4\cos^3 2x - 3\cos 2x$ và rút gọn được PT:

$$4\cos^4 2x - 3\cos^2 2x - 1 = 0 \Leftrightarrow (\cos^2 2x - 1)(4\cos^2 2x + 1) = 0.$$

Ta được nghiệm $\cos^2 2x = 1 \Leftrightarrow \sin 2x = 0 \Leftrightarrow x = \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$).

*Lưu ý.* Việc giải PT lượng giác có hai hướng thường gặp: (1) Quy về phương trình bậc 2, bậc 3,... đối với sin hoặc côsin của một góc nào đó; (2) Biến đổi phương trình về dạng tích. Các số hạng $\cos^2 3u$, $\sin^2 3u$ thường được hạ bậc để đưa về $\cos 6u$ rồi sau đó dùng công thức góc nhân ba để đưa về $\cos 2u$.

**Bài luyện tập.** Giải phương trình $\sin^2 3x = 4\cos 4x + 3$.

### Câu II.2 Khối B

*Giải phương trình $1 + \sin x + \cos x + \sin 2x + \cos 2x = 0$.*

**Hướng dẫn giải.** Để ý rằng $1 + \sin 2x = (\sin x + \cos x)^2$, $\cos 2x = (\cos x + \sin x)(\cos x - \sin x)$; hoặc $\sin 2x + 1 + \cos 2x = 2\sin x\cos x + 2\cos^2 x = 2\cos x(\sin x + \cos x)$. Biến đổi PT về dạng tích:

$$(\sin x + \cos x)(2\cos x + 1) = 0.$$

Đến đây việc giải tiếp không còn gì khó khăn.

*Lưu ý.* Các số hạng có chứa thừa số $\sin x \pm \cos x$ thường gặp là $1 \pm \sin 2x$, $\cos 2x$, $1 \pm \tan x$, $1 \pm \cot x$, $\sin^3 x \pm \cos^3 x$, $\sin^4 x - \cos^4 x$,...

**Bài luyện tập.** Giải phương trình $\sin^3 x - \cos^3 x = 1 - \cot x + \cos 2x$.

### Câu II.2 Khối D

*Giải phương trình $\cos^4 x + \sin^4 x + \cos\left(x - \dfrac{\pi}{4}\right)\sin\left(3x - \dfrac{\pi}{4}\right) - \dfrac{3}{2} = 0$.*

**Hướng dẫn giải.** Thay $\cos^4 x + \sin^4 x = 1 - 2\sin^2 x\cos^2 x = 1 - \dfrac{1}{2}\sin^2 2x$,

$$\cos\left(x - \frac{\pi}{4}\right)\sin\left(3x - \frac{\pi}{4}\right) = \frac{1}{2}\left[\sin\left(4x - \frac{\pi}{2}\right) + \sin 2x\right]$$

và $\sin\left(4x - \dfrac{\pi}{2}\right) = -\cos 4x = 2\sin^2 2x - 1$ vào PT ban đầu và biến đổi để được PT $\sin^2 2x + \sin 2x - 2 = 0$. Bạn đọc tự giải tiếp.

*Lưu ý.* Các biến đổi thường gặp:

$$\cos^4 x + \sin^4 x = 1 - \frac{1}{2}\sin^2 2x = \frac{1 + \cos^2 2x}{2} = \frac{3 + \cos 4x}{4}$$

$$\cos^6 x + \sin^6 x = 1 - \frac{3}{4}\sin^2 2x = \frac{1 + 3\cos^2 2x}{4} = \frac{5 + 3\cos 4x}{8}.$$

**Bài luyện tập.** Giải phương trình $\cos^4 x + \sin^4 x - 2\left(\cos^6\dfrac{x}{2} + \sin^6\dfrac{x}{2}\right) + 1 = 0$.
