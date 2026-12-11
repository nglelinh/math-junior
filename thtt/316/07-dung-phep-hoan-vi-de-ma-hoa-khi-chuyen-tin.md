---
layout: thtt_article
title: "Dùng phép hoán vị để mã hóa khi chuyển tin"
slug: "07-dung-phep-hoan-vi-de-ma-hoa-khi-chuyen-tin"
section: "Toán học và đời sống"
author: "Thanh Vân (Hà Nội)"
issue: 316
month: "10"
year: 2003
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/316/07-dung-phep-hoan-vi-de-ma-hoa-khi-chuyen-tin/
---

**1.** Phép hoán vị, chỉnh hợp, tổ hợp có nhiều ứng dụng trong toán học. Bài này giới thiệu một ứng dụng đơn giản của phép hoán vị để mã hóa giữ được bí mật khi chuyển tin.

Theo định nghĩa thì số hoán vị của $n$ số tự nhiên đầu tiên (kí hiệu $P_n$) được xác định bởi công thức:
$$P_n = n! = 1 \times 2 \times 3 \times \dots \times (n - 1) \times n.$$

Tích số trên chính là số các cách sắp xếp khác nhau của $n$ số tự nhiên đầu tiên, mỗi cách sắp xếp là một hoán vị. Ví dụ với $n = 3$ ta có $3! = 1 \times 2 \times 3 = 6$ cách sắp xếp (đổi chỗ) bộ ba số $(1\; 2\; 3)$ như sau: $(1\; 2\; 3)$, $(1\; 3\; 2)$, $(2\; 1\; 3)$, $(2\; 3\; 1)$, $(3\; 1\; 2)$, $(3\; 2\; 1)$.

Cách đầu tiên là giữ nguyên vị trí ban đầu (phép hoán vị đồng nhất hoặc phép thế đồng nhất).

**2.** Người ta có thể dùng một trong 5 phép hoán vị trên của 3 kí tự (trừ hoán vị đồng nhất) làm khóa mã để mã hóa bản tin nhằm giữ bí mật bản tin này, không cho người ngoài cuộc biết. Ví dụ Hùng gửi cho Dũng bản tin $T$ sau đây:

$$T = \text{TRĂM NĂM TRONG CÕI NGƯỜI TA}$$

và dùng hoán vị $(2\; 3\; 1)$ làm *khóa mã*.

Để tránh nhầm lẫn, người ta viết lại bản tin thành từng nhóm 3 kí tự tương ứng như ở dưới đây, được *bản tin* $R =$

```text
TRĂ  MNĂ  MTR  ONG  CÕI  NGƯ  ỜIT  AXX
123  123  123  123  123  123  123  123
```

*(2 chữ XX được thêm vào cuối bản tin cho đủ nhóm 3).* Sau đó đổi chỗ các kí tự theo khóa mã là hoán vị $(2\; 3\; 1)$ sẽ thu được *bản mã* $M =$

```text
RĂT  NĂM  TRM  NGO  ÕIC  GƯN  ITỜ  XXA
231  231  231  231  231  231  231  231
```

Nếu chọn hoán vị khác làm khóa mã thì cùng bản tin trên ta sẽ thu được bản mã khác. Không biết khóa mã thì không đọc được bản mã này.

**3.** Bằng cách nào đó Hùng đã báo cho Dũng biết *khóa* đã dùng để mã hóa bản tin, do đó khi nhận được bản mã, Dũng phải dùng *khóa dịch mã* (ngược lại với khóa mã) để chuyển bản mã $M$ thành bản tin $T$. Từ khóa mã $(2\; 3\; 1)$, Dũng tìm được khóa dịch mã như sau:

$$\text{Khóa mã: } \begin{pmatrix} 1 & 2 & 3 \\ 2 & 3 & 1 \end{pmatrix} \qquad \text{Khóa dịch mã: } \begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \end{pmatrix}$$

Đặt hoán vị $(3\; 1\; 2)$ vào bản mã $M$ rồi thực hiện phép đổi chỗ theo khóa dịch mã (1 thành 3, 2 thành 1, 3 thành 2) ta thu được bản tin $R$ rồi thực hiện ngắt chữ thì được bản tin $T$:

```text
M = RĂT  NĂM  TRM  NGO  ÕIC  GƯN  ITỜ  XXA
    312  312  312  312  312  312  312  312

R = TRĂ  MNĂ  MTR  ONG  CÕI  NGƯ  ỜIT  AXX

T = TRĂM NĂM TRONG CÕI NGƯỜI TA XX
```

Dũng đã đọc được bản tin mà Hùng gửi cho.

Nếu $n$ lớn thì số hoán vị khác nhau càng lớn, tức là số khóa để lựa chọn càng nhiều, do đó độ phức tạp của bản mã càng cao, cũng có nghĩa là độ bảo mật bản tin càng cao hơn.

Ngày nay, có máy vi tính, người ta đã ứng dụng phép hoán vị để lập ra các khóa mã rất phức tạp, có độ bảo mật cao, ví dụ như hệ thống mã với khóa mã công khai *(Public Key Cryptosystem)*.
