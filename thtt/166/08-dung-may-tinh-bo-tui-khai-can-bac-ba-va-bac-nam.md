---
layout: thtt_article
title: "Dùng máy tính bỏ túi khai căn bậc ba và bậc năm"
slug: "08-dung-may-tinh-bo-tui-khai-can-bac-ba-va-bac-nam"
section: "Toán học và đời sống"
author: "Nguyễn Dũng"
issue: 166
month: "5–6"
year: 1989
magazine_pages: "15–16"
lang: vi
permalink: /thtt/166/08-dung-may-tinh-bo-tui-khai-can-bac-ba-va-bac-nam/
---

Máy tính điện tử loại bỏ túi thô sơ không có nút bấm khai căn bậc ba. Nhưng nhờ có nút bấm khai căn bậc hai ta có thể khai căn bậc ba bằng công thức:

$$\frac{1}{3} = \frac{1}{4} + \frac{1}{4^2} + \frac{1}{4^3} + \dots \tag{1}$$

Vế phải là tổng các số hạng của một cấp số nhân vô hạn.

Như vậy muốn khai căn bậc ba của số $a$ ta có thể khai căn bậc bốn của $a$, rồi lại khai căn bậc bốn của kết quả đó, cứ làm như vậy nhiều lần, cuối cùng nhân tất cả các kết quả với nhau. Những căn bậc rất cao của $a$ không cần kể đến vì chúng xấp xỉ bằng $1$.

Thực tế ta có chương trình đơn giản và dễ nhớ sau đây. Trong chương trình $\sqrt{}^{\,2}$, $\sqrt{}^{\,4}$, $\sqrt{}^{\,8}$ là ký hiệu nút căn bậc hai bấm hai lần, bốn lần, tám lần tương đương với căn bậc $4$, bậc $16$, bậc $256$:

$$\begin{aligned}
&a \times \sqrt{}^{\,2} \\
&\times \sqrt{}^{\,4} \times \sqrt{}^{\,8} \\
&= \sqrt{}^{\,2}
\end{aligned}$$

*Giải thích:*
- **Dòng 1:** số $a$ được nhân với căn bậc $4$ của nó.
- **Dòng 2:** kết quả dòng trên được nhân với căn bậc $16$ của chính nó rồi kết quả mới này được nhân với căn bậc $256$ của nó.
- **Dòng 3:** nút `=` làm xuất hiện kết quả của các phép nhân trên. Căn bậc $4$ của các kết quả này chính là giá trị gần đúng của $\sqrt[3]{a}$.

Như vậy dòng 1 tính $b = a^{1 + 1/4}$. Dòng 2 tính $c = b^{1 + 1/16}$ rồi tính $c^{1 + 1/256}$; $c^{1 + 1/256}$ chính là $a$ với số mũ:

$$1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{255}}. \tag{2}$$

*(Ghi chú: thực chất bậc của số hạng cuối sau 3 bước nhân là $1/4^7$ vì $(1 + \frac{1}{4})(1 + \frac{1}{4^2})(1 + \frac{1}{4^4}) = 1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^7}$.)*

Khi lấy căn bậc $4$ ở dòng 3 của chương trình, số mũ (2) được chia cho $4$ và trở thành khúc đầu của (1).

Thí dụ, lấy $a = 2$ ta được căn bậc ba của $a$ bằng $1{,}2599164$, kết quả này chính xác tới $5$ chữ số, lập phương của nó bằng $1{,}9999778$. Muốn có kết quả chính xác hơn chỉ cần thêm vào dòng 2 phép $\times \sqrt{}^{\,16}$. Ta sẽ được kết quả chính xác tới $7$ chữ số.

Nếu $a$ là một số lớn hơn $100$ hoặc nhỏ hơn $1/100$ thì ta nên dịch chuyển dấu phẩy trước khi khai căn bậc ba. Thí dụ, nếu $a = 1989$ thì ta tính căn bậc ba của $1{,}989$ rồi nhân kết quả với $10$.

Chương trình có ưu điểm là không sử dụng bộ nhớ, điều này quan trọng khi máy đang phải nhớ một số.

Muốn khai căn bậc $5$ ta dùng công thức:

$$\frac{1}{5} = \frac{1}{4} - \frac{1}{4^2} + \frac{1}{4^3} - \dots$$

Chương trình tính căn bậc $5$ cũng đơn giản như chương trình tính căn bậc $3$:

$$\begin{aligned}
&a : \sqrt{}^{\,2} \\
&\times \sqrt{}^{\,4} \times \sqrt{}^{\,8} \\
&= \sqrt{}^{\,2}
\end{aligned}$$

*Ứng dụng.* Thực tế thường lâu lâu chúng ta mới phải tính căn bậc $3$ hoặc căn bậc $5$, vì thế các chương trình đơn giản trên hầu như khắc phục được việc máy tính thiếu nút căn bậc ba.

Khi không khí bị nén nhanh không kịp truyền nhiệt sang các vật khác, thì áp suất chất khí tăng tỉ lệ nghịch với thể tích mũ $1{,}4$, nhiệt độ tuyệt đối chất khí tăng tỉ lệ nghịch với thể tích mũ $0{,}4$. Khi đó, nếu tỉ số nén (tỉ số giữa thể tích đầu và thể tích cuối) là $a$ thì tỉ lệ tăng áp suất và tỉ lệ tăng nhiệt độ tuyệt đối là $a^{7/5}$ và $a^{2/5}$.

Số $a^{2/5}$ được tính bằng chương trình khai căn bậc $5$, nhưng bớt đi một lần bấm nút $\sqrt{\phantom{x}}$ cuối cùng.
