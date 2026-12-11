---
layout: thtt_article
title: "Thuật toán Slowinsky và số nguyên tố Mersenne"
slug: "12-thuat-toan-slowinsky-va-so-nguyen-to-mersenne"
section: "Bạn có biết"
author: "Bùi Ngọc Hiển (Bà Rịa – Vũng Tàu)"
issue: 276
month: "06"
year: 2000
magazine_pages: "22"
pages: "22"
lang: vi
permalink: /thtt/276/12-thuat-toan-slowinsky-va-so-nguyen-to-mersenne/
---

Trong quyển *Số học – Bà Chúa của Toán học* (Hoàng Chúng, NXB Giáo dục – 1997), tác giả có viết:

> *«... Với một số $A$ rất lớn, việc xác định $A$ có là số nguyên tố (SNT) hay không là vấn đề không đơn giản, vì phải thực hiện rất nhiều phép tính. Cho đến 1985, SNT lớn nhất mà người ta biết được là số $2^{132049} - 1$, gồm $39751$ chữ số trong hệ ghi số thập phân... Gần đây, hai sinh viên Mĩ đã tìm ra một SNT lớn hơn nữa, đó là số $2^{216091} - 1$, gồm $65050$ chữ số!...»*

Như vậy, với cách thử quen thuộc và đơn giản nhất mà học sinh lớp 6 nào cũng biết, lần lượt tìm xem $A$ có chia hết cho số nào trong các số nhỏ hơn $A$ không, thì muốn tìm tất cả các SNT có ít hơn $20$ chữ số, ngay với những máy siêu điện toán cũng phải mất hàng thế kỉ!

Vì thế, những nhà săn tìm SNT, trong đó có **D. Slôuynxki** (David Slowinsky), thường giới hạn sự tìm kiếm của mình vào một nhóm số nào đó, thí dụ các *số Mecxen* (Mersenne), là những số có dạng $2^p - 1$, trong đó bản thân số $p$ cũng là một SNT. Hai SNT lớn vừa kể trên đều có dạng này.

David Slowinsky là một nhà khoa học làm việc trên các máy siêu điện toán *Cray* — những máy vi tính do S. Cray (Seymour Cray: 1925–1996), kĩ sư điện tử người Mĩ thiết kế — tại phòng thí nghiệm Harwell của Viện Kĩ thuật AEA, Anh quốc. Slowinsky đã soạn một phần mềm kiểm tra tính nguyên tố của một số Mersenne với một thuật toán đơn giản như sau:

Với một số Mersenne $M = 2^p - 1$. Đầu tiên lấy $L = 4$; $S = L^2 \to S_2 = S - 2 \to R \equiv S_2 \pmod{M}$. Lấy $L = R < M$. Lặp lại quá trình sau $p - 2$ lần, nếu $R = 0$, thì $M$ là một SNT.

**Thí dụ 1.** $M = 2^5 - 1 = 31$; $p - 2 = 5 - 2 = 3$.
1. $L = 4 \to S = 4^2 = 16 \to S_2 = 16 - 2 = 14 \to R \equiv 14 \pmod{31}$ lấy $R = 14$.
2. $L = 14 \to S = 14^2 = 196 \to S_2 = 196 - 2 = 194 \to R \equiv 194 \pmod{31}$ lấy $R = 8$.
3. $L = 8 \to S = 8^2 = 64 \to S_2 = 64 - 2 = 62 \to R \equiv 62 \pmod{31}$ lấy $R = 0$.

Vậy $M = 2^5 - 1 = 31$ là một SNT.

**Thí dụ 2.** $M = 2^7 - 1 = 127$; $p - 2 = 7 - 2 = 5$.
1. $L = 4 \to S = 4^2 = 16 \to S_2 = 16 - 2 = 14 \to R \equiv 14 \pmod{127}$ lấy $R = 14$.
2. $L = 14 \to S = 14^2 = 196 \to S_2 = 196 - 2 = 194 \to R \equiv 194 \pmod{127}$ lấy $R = 67$.
3. $L = 67 \to S = 67^2 = 4489 \to S_2 = 4489 - 2 = 4487 \to R \equiv 4487 \pmod{127}$ lấy $R = 42$.
4. $L = 42 \to S = 42^2 = 1764 \to S_2 = 1764 - 2 = 1762 \to R \equiv 1762 \pmod{127}$ lấy $R = 111$.
5. $L = 111 \to S = 111^2 = 12321 \to S_2 = 12321 - 2 = 12319 \to R \equiv 12319 \pmod{127}$ lấy $R = 0$.

Vậy $M = 2^7 - 1 = 127$ là một SNT.

Đối với những số $p$ lớn, thuật toán này nhanh hơn thuật toán phân tích ra thừa số rất nhiều lần. Tuy vậy, chương trình phải thực hiện những phép tính bình phương của những số có hàng trăm ngàn chữ số. Slowinsky đã tích hợp những *shortcut* về phép nhân để tăng tốc cho chương trình. Nhờ đó máy siêu điện toán *Cray–2* của ông đã chỉ mất $19$ giờ để kiểm tra một con số lớn đến nỗi, theo Slowinsky, nếu tất cả các hạt vi mô của các nguyên tử trong toàn vũ trụ đều là những máy *Cray*, và đã làm việc từ khi có thời gian đến nay, chỉ dùng cách phân tích ra thừa số nguyên tố, thì vẫn còn chưa xong (!).

SNT mà Slowinsky tìm ra với thuật toán trên là số $2^{756839} - 1$. Số này nếu viết trong hệ thập phân sẽ có tất cả **$227\,832$ chữ số** — ở đây xin nhắc lại lưu ý của tác giả *Số học – Bà Chúa của Toán học* rằng số một tỉ cũng mới có $10$ chữ số mà thôi; nên SNT mới này nếu viết ra (trong hệ thập phân) thì phải mất khoảng $30$ trang văn bản bình thường.

*(Theo «A Broken Record» của Carl Zimmer)*
