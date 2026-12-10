---
layout: thtt_article
title: "Phương trình đại số và ứng dụng chứng minh một số là vô tỉ"
slug: "06-phuong-trinh-dai-so-va-ung-dung-chung-minh-so-vo-ti"
section: "Tìm hiểu sâu thêm toán học phổ thông"
category: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Thống Nhất"
issue: 108
month: "5–6"
year: 1979
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/108/06-phuong-trinh-dai-so-va-ung-dung-chung-minh-so-vo-ti/
prev_url: /thtt/108/05-hinh-phong-lang-tru-va-cong-thuc-the-tich/
next_url: /thtt/108/07-mot-tinh-chat-ly-thu-cua-so-vo-ty/
---

Các bạn đã được giới thiệu phương pháp chứng minh số $\sqrt{2}$ là số vô tỉ trong chương trình phổ thông. Áp dụng kiểu lập luận số học đó, các bạn cũng sẽ chứng minh được một loạt các số, chẳng hạn như $\sqrt{3}$, $\sqrt{6}$, $\sqrt{5}$ là các số vô tỉ.

Ở bài báo này tôi xin giới thiệu với các bạn một phương pháp để có thể làm được việc đó, thông qua việc xét nghiệm hữu tỉ của một phương trình đại số.

Người ta gọi phương trình đại số bậc $n$ là phương trình có dạng:

$$c_n x^n + c_{n-1} x^{n-1} + \dots + c_1 x + c_0 = 0 \tag{1}$$

trong đó ẩn số là $x$, còn $c_n, c_{n-1}, \dots, c_1, c_0$ là các số nào đó (riêng $c_n \ne 0$) gọi là các hệ số của phương trình $(1)$.

Ở trường phổ thông các bạn đã xét phương trình đại số bậc $2$, bậc $4$ trùng phương khá kỹ. Ở đây ta xét các phương trình đại số bậc $n$ mà các hệ số của nó là các số nguyên (nếu các hệ số là số hữu tỉ, các bạn cũng có thể biến đổi tương đương về phương trình có hệ số nguyên).

Bây giờ chúng ta chứng minh một định lí.

## Định lí về nghiệm hữu tỉ

**Định lí.** Nếu phương trình đại số bậc $n$ với các hệ số nguyên

$$c_n x^n + c_{n-1} x^{n-1} + \dots + c_1 x + c_0 = 0$$

có nghiệm hữu tỉ là $a/b$, với $a, b$ là các số nguyên nguyên tố cùng nhau, thì $a$ là ước của $c_0$, còn $b$ là ước của $c_n$.

*Chứng minh.* Do $a/b$ là nghiệm của $(1)$ nên thay $x = a/b$ ta có:

$$c_n (a/b)^n + c_{n-1} (a/b)^{n-1} + \dots + c_1 (a/b) + c_0 = 0. \tag{2}$$

Nhân cả hai vế với $b^n$ ta có:

$$c_n a^n + c_{n-1} a^{n-1} b + \dots + c_1 a b^{n-1} + c_0 b^n = 0. \tag{3}$$

Đẳng thức $(3)$ có thể viết:

$$c_n a^n = -c_{n-1} a^{n-1} b - \dots - c_1 a b^{n-1} - c_0 b^n$$

hay:

$$c_n a^n = b\left(-c_{n-1} a^{n-1} - \dots - c_1 a b^{n-2} - c_0 b^{n-1}\right).$$

Do đó $b$ là ước của $c_n a^n$, nhưng $a$ và $b$ là hai số nguyên tố cùng nhau nên $b$ phải là ước của $c_n$.

Ta lại viết $(3)$ dưới dạng:

$$c_0 b^n = a\left(-c_n a^{n-1} - \dots - c_1 b^{n-1}\right).$$

Từ đó $a$ là ước của $c_0 b^n$, do $a$ và $b$ là hai số nguyên tố cùng nhau nên $a$ là ước của $c_0$. Định lí được chứng minh.

Từ đó ta rút ra, khi $c_n = 1$ thì:

**Hệ quả.** Nếu phương trình đại số bậc $n$ với các hệ số nguyên:

$$x^n + c_{n-1} x^{n-1} + \dots + c_1 x + c_0 = 0$$

có nghiệm hữu tỉ thì nghiệm đó phải là nghiệm nguyên và là ước của $c_0$.

## Các thí dụ áp dụng và bài tập

Sau đây ta xét một số thí dụ áp dụng để chứng minh một số là một số vô tỉ.

**Thí dụ 1.** Chứng minh $\sqrt{7}$ là số vô tỉ.

*Lời giải.* Ta thấy $\sqrt{7}$ là nghiệm của phương trình:

$$x^2 - 7 = 0. \tag{4}$$

Ở đây $n = 2$, $c_2 = 1$, $c_0 = -7$, $c_1 = 0$.

Mặt khác theo hệ quả thì nếu phương trình $(4)$ có nghiệm hữu tỉ thì nghiệm đó là số nguyên và là ước của $-7$. Ta thử tất cả các ước của $-7$ là $1, -1, 7, -7$ nhưng không có số nào trong chúng là nghiệm của $(4)$. Vậy phương trình $(4)$ không có nghiệm hữu tỉ, suy ra $\sqrt{7}$ là số vô tỉ.

Các bạn thử áp dụng chứng minh số $\sqrt[3]{79}$ là số vô tỉ và chứng minh các kết quả sau:

**Bài tập 1.** Chứng minh rằng số $\sqrt[n]{a}$, với $a$ và $n$ là các số nguyên dương, hoặc là số vô tỉ hoặc là số nguyên.

**Bài tập 2.** Chứng minh $\dfrac{4}{16 - 3\sqrt{15}}$ là số vô tỉ.

Bây giờ ta xét tiếp:

**Thí dụ 2.** Chứng minh số $\sqrt{2} + \sqrt{3}$ là số vô tỉ.

*Lời giải.* Giả sử $x = \sqrt{2} + \sqrt{3} \iff x - \sqrt{2} = \sqrt{3}$. Bình phương hai vế ta có:

$$\begin{aligned}
x^2 - 2x\sqrt{2} + 2 &= 3 \\
\implies x^2 - 1 &= 2x\sqrt{2} \\
\implies x^4 - 2x^2 + 1 &= 8x^2 \\
\implies x^4 - 10x^2 + 1 &= 0. \tag{5}
\end{aligned}$$

Như vậy $\sqrt{2} + \sqrt{3}$ là nghiệm của $(5)$.

Áp dụng hệ quả ta thấy ngay $(5)$ không có nghiệm hữu tỉ (các bạn xét lấy) nên $\sqrt{2} + \sqrt{3}$ là số vô tỉ.

Các bạn áp dụng làm các bài tập:

**Bài tập 3.** Chứng minh số $\sqrt[3]{2} - \sqrt{3}$ là số vô tỉ.

**Bài tập 4.** Chứng minh số $\sqrt[3]{5} - \sqrt{3}$ là số vô tỉ.

Bây giờ ta xét tới các thí dụ dạng lượng giác:

**Thí dụ 3.** Chứng minh $\cos 20^\circ$ là số vô tỉ.

*Lời giải.* Giả sử $x = \cos 20^\circ$, ta có:

$$\cos 3x = 4\cos^3 x - 3\cos x$$

nên $\cos 60^\circ = 4\cos^3 20^\circ - 3\cos 20^\circ$ hay $\dfrac{1}{2} = 4\cos^3 20^\circ - 3\cos 20^\circ$.

Suy ra $\dfrac{1}{2} = 4x^3 - 3x$, hay:

$$8x^3 - 6x - 1 = 0. \tag{6}$$

Vậy $\cos 20^\circ$ là nghiệm của $(6)$. Nhưng theo định lí ở trên thì $(6)$ nếu có nghiệm hữu tỉ thì chỉ là trong các số:

$$\pm 1, \quad \pm \frac{1}{2}, \quad \pm \frac{1}{4}, \quad \pm \frac{1}{8}.$$

Nhưng thử các giá trị đó vào $(6)$ đều không thỏa mãn, vậy $(6)$ không có nghiệm hữu tỉ, tức là $\cos 20^\circ$ là số vô tỉ.

Các bạn hãy làm các bài tập:

**Bài tập 5.** Chứng minh $\sin 10^\circ$ là số vô tỉ.

**Bài tập 6.** Nếu $\cos 2x$ là số vô tỉ thì các số $\sin x$, $\cos x$ và $\operatorname{tg} x$ cũng là các số vô tỉ.
