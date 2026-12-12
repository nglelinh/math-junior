---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 585 – Phương trình có vô nghiệm không?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 589
month: 7
year: 2026
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/589/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: ĐÚNG HAY KHÔNG?

*(Đề đăng trên TH&TT số 585, tháng 3 năm 2026)*

**Phân tích sai lầm.** Mỗi nghiệm của phương trình $a + b + c = 91$ là một bộ số có tính thứ tự $(a; b; c)$, trong khi mỗi kết quả có thể xảy ra của phép thử (hay mỗi phần tử của không gian mẫu), mỗi kết quả thuận lợi của biến cố (hay mỗi phần tử của biến cố) có dạng $\{a; b; c\}$, ở đó $a, b, c$ không tính thứ tự. Do đó $\lvert \Omega \rvert = C_{90}^2 - 45 \cdot 3 = 3870$ trong lời giải của bạn Giang là không đúng.

**Lời giải đúng.** Gọi $M$ là biến cố cần tính xác suất. Ta thấy rằng, phương trình $a + b + c = 91$ có $C_{90}^2$ nghiệm nguyên dương.

Trong số các nghiệm nguyên dương $(a; b; c)$ đó, không có nghiệm nào thỏa mãn $a = b = c$.

Nếu $\begin{cases} a = b \ne c \\ a + b + c = 91 \end{cases} \Rightarrow \begin{cases} a \ne c \\ 2a + c = 91 \end{cases}$ thì có $45$ cách chọn $a$ (là số nguyên dương từ $1$ đến $45$) và mỗi cách chọn $a$ có một cách chọn $b$ và $c$. Do đó, trong số các nghiệm nguyên dương $(a; b; c)$ của phương trình $a + b + c = 91$, có $45$ nghiệm thỏa mãn $a = b \ne c$. Tương tự, cũng sẽ có $45$ nghiệm thỏa mãn $a \ne b = c$, có $45$ nghiệm thỏa mãn $b \ne a = c$. Từ đó suy ra số nghiệm nguyên dương $(a; b; c)$ của phương trình $a + b + c = 91$ sao cho $a, b, c$ đôi một phân biệt là $C_{90}^2 - 45 \cdot 3$. Ta lưu ý rằng, mỗi kết quả có thể xảy ra của phép thử (tức là mỗi phần tử của không gian mẫu) có dạng $\{a; b; c\}$ và ứng với $3!$ nghiệm nguyên dương $(a; b; c)$ của phương trình $a + b + c = 91$ ($a, b, c$ đôi một phân biệt).

Vậy

$$\lvert \Omega \rvert = \frac{C_{90}^2 - 45 \cdot 3}{3!} = \frac{3870}{6} = 645.$$

Nếu ba số $a, b, c$ có tổng bằng $91$ và lập thành cấp số nhân có công bội $q$ nguyên dương thì

$$a + aq + aq^2 = 91 \Rightarrow 1 + q + q^2 \in \text{Ư}(91) = \{1; 7; 13; 91\} \Rightarrow q \in \{2; 3; 9\}.$$

Từ đó tìm ra các tập con gồm $3$ phần tử của $A$ sao cho $3$ phần tử đó có tổng bằng $91$ và chúng lập thành cấp số nhân có công bội là số nguyên dương là $\{1; 9; 81\}, \{7; 21; 63\}, \{13; 26; 52\}$.

Có $3$ kết quả thuận lợi cho biến cố $M$, $\lvert M \rvert = 3$.

Vậy $P(M) = \frac{\lvert M \rvert}{\lvert \Omega \rvert} = \frac{3}{645} = \frac{1}{215}$.

*Nhận xét.* Các bạn Nguyễn Hùng Cường (Gia Lai), Vũ Đức Duy (TP. Hồ Chí Minh), Trần Gia Phú (Hưng Yên), Lê Nguyễn Khánh Triều (Đà Nẵng) đã phát hiện được sai lầm và đưa ra lời giải đúng. Xin hoan nghênh các bạn.

*Kihivi*

## PHƯƠNG TRÌNH CÓ VÔ NGHIỆM KHÔNG?

Trong đề kiểm tra có bài toán sau: *Giải phương trình: $\sqrt{2}(\cos x + \sin x) = \tan 3x + \cot 3x$ (*).*

**Một học sinh đã có lời giải như sau:**

Điều kiện: $\sin 3x \cos 3x \ne 0 \Leftrightarrow \sin 6x \ne 0 \Leftrightarrow x \ne \frac{k\pi}{6}$ ($k \in \mathbb{Z}$). Với $x \ne \frac{k\pi}{6}$ ta có:

$$\text{VT} = \sqrt{2}(\cos x + \sin x) = 2\cos\left(x - \frac{\pi}{4}\right) \Rightarrow \text{VT} \le 2;$$

$$\text{VP} = \tan 3x + \cot 3x = \tan 3x + \frac{1}{\tan 3x} \ge 2.$$

Do đó:

$$(*) \Leftrightarrow \begin{cases} \tan 3x + \dfrac{1}{\tan 3x} = 2 \\ \cos\left(x - \dfrac{\pi}{4}\right) = 1 \end{cases} \Leftrightarrow \begin{cases} \tan^2 3x - 2\tan 3x + 1 = 0 \\ \cos\left(x - \dfrac{\pi}{4}\right) = 1 \end{cases} \Leftrightarrow \begin{cases} (\tan 3x - 1)^2 = 0 \\ x - \dfrac{\pi}{4} = n2\pi \end{cases} \Leftrightarrow \begin{cases} \tan 3x = 1 \\ x = \dfrac{\pi}{4} + n2\pi \end{cases}.$$

Ta thấy $\tan 3\left(\frac{\pi}{4} + n2\pi\right) = \tan\frac{3\pi}{4} = -1 \ne 1$.

Vậy phương trình đã cho vô nghiệm.

*Theo bạn phương trình có vô nghiệm không?*

*Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên)*
