---
layout: thtt_article
title: "Thuật toán kì diệu xác định số nguyên tố nhờ máy tính"
slug: "01-thuat-toan-ki-dieu-xac-dinh-so-nguyen-to-nho-may-tinh"
section: "Bìa 2"
author: "Nguyễn Văn Thiêm (Theo Science & Vie tháng 11-2002, Junior - Science & Vie tháng 10-2002)"
issue: 307
month: "01"
year: 2003
magazine_pages: "Bìa 2, tiếp tr. 2"
pages: "Bìa 2, 2"
lang: vi
permalink: /thtt/307/01-thuat-toan-ki-dieu-xac-dinh-so-nguyen-to-nho-may-tinh/
---

Tháng 8-2002, một êkip ba nhà nghiên cứu Ấn Độ ở Viện công nghệ Kanpur là nhà Tin học Manindra Agrawal và hai sinh viên Neeraj Kayal, Nitin Saxena, đã hoàn thiện một thuật toán, chỉ viết có 13 dòng, cho phép xác định chắc chắn tính nguyên tố của những số rất lớn (có tới hàng trăm chữ số). Kết quả này rất quan trọng. Trong các phương pháp cổ điển số lượng phép toán cần thiết để kiểm tra xem một số có nguyên tố hay không tăng rất nhanh khi các chữ số của số cần kiểm tra tăng lên. Đến mức, với những số rất lớn, một máy điện toán phải hoạt động liên tục trong nhiều tỉ năm! Việc làm của các nhà nghiên cứu Ấn Độ là phi thường vì đã thành công ở chỗ mà biết bao người thất bại. Thuật toán của họ vừa đơn giản vừa có hiệu quả: thời gian tính trên máy điện toán là vừa phải, vài ngày, thậm chí vài giờ và đặc biệt cho phép xác định chắc chắn một số có nguyên tố hay không. Đây là một *công thức thần diệu*, một tổ hợp khôn khéo những thử nghiệm toán học nhỏ, xem xét một cách có phương pháp tất cả những tính chất của số cần kiểm tra mà kết quả dứt khoát: chỉ cần một trong những thử nghiệm đó thất bại là số đó không nguyên tố, nếu không thì số đó nhất định là số nguyên tố. Sau đây là thuật toán cho phép kiểm chứng chắc chắn một số có nguyên tố hay không:

### The Algorithm

Input: integer $n > 1$

1. if ($n$ is of the form $a^b$, $b > 1$) output COMPOSITE;
2. $r = 2$;
3. while ($r < n$) \{
4. &nbsp;&nbsp;&nbsp;&nbsp;if ($\gcd(n, r) \ne 1$) output COMPOSITE;
5. &nbsp;&nbsp;&nbsp;&nbsp;if ($r$ is prime)
6. &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;let $q$ be the largest prime factor of $r - 1$;
7. &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if ($q \ge 4\sqrt{r}\log n$) and ($n^{\frac{r-1}{q}} \not\equiv 1 \pmod r$)
8. &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break;
9. &nbsp;&nbsp;&nbsp;&nbsp;$r \leftarrow r + 1$;
10. \}
11. for $a = 1$ to $2\sqrt{r}\log n$
12. &nbsp;&nbsp;&nbsp;&nbsp;if ($(x - a)^n \not\equiv (x^n - a) \pmod{x^r - 1, n}$) output COMPOSITE;
13. output PRIME;

**Giải thích:** Algorithm: thuật toán; input: nhập vào; integer: số nguyên; form: dạng; output: in ra; composite: hợp số; while: khi; $\gcd$: ƯCLN; prime: số nguyên tố; let: đặt, gọi; largest: lớn nhất; factor: ước số; break: thoát; for: với. Dòng số 9 là gán $r + 1$ vào $r$.

Ta thấy rằng đáng lẽ đi trực tiếp vào bài toán, các nhà nghiên cứu Ấn Độ đã khéo léo xây dựng một dãy đẳng thức, căn cứ vào những kết quả đại số tương đối đơn giản và có thể xác minh trong một thời gian tính theo đa thức mà trước đây thời gian tính theo hàm số mũ.

Nhìn lại lịch sử năm 240 trước công nguyên đã có thuật toán đầu tiên của nhà toán học Hy Lạp Eratosthene xác định tính nguyên tố của một số nhưng mất quá nhiều thời gian. Sau đó, các nhà toán học đã tìm ra những thuật toán có hiệu quả hơn, nhanh hơn nhiều. Tuy nhiên những thuật toán đó dù nhờ máy tính vẫn tốn rất nhiều thời gian, và không một thuật toán nào trong số đó tạo thành một phép thử có ý nghĩa thuần túy toán học: đó là những thuật toán cho lời giải có thể sai, hoặc quá dựa vào những giả thuyết toán học chưa được chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/photos/aks-authors.webp' | relative_url }}" alt="Ba nhà nghiên cứu Ấn Độ Manindra Agrawal, Neeraj Kayal và Nitin Saxena">
  <figcaption>Ba nhà nghiên cứu Ấn Độ tác giả thuật toán kiểm tra số nguyên tố AKS (Viện Công nghệ Kanpur)</figcaption>
</figure>

Về thuật toán của các nhà nghiên cứu Ấn Độ, tất nhiên các nhà toán học trên toàn thế giới đã lao vào xem xét thuần túy về mặt toán học của thuật toán đó, và cho đến lúc này, họ chưa phát hiện được sai lầm nào. Tất cả mọi người đã thốt lên: nhưng làm sao mà người ta đã không nghĩ ra trước? Vì, trong công thức đó không có gì là quá mới lạ.

Thực ra, thuật toán của êkip các nhà tin học Ấn Độ (cũng như nhiều trình tự tin học hóa khác ngày nay rất phổ biến) căn cứ vào *định lí nhỏ Fermat* được khám phá ra từ thế kỉ 17:

> *Cho số nguyên tố $p$. Với số nguyên $a$ bất kì thì*
> $$a^p \equiv a \pmod p.$$

Các nhà tin học Ấn Độ đã khái quát hóa định lí nhỏ của Fermat như sau:

**Định lí.** *Giả sử hai số tự nhiên $a$ và $p$ nguyên tố cùng nhau thì $p$ là số nguyên tố khi và chỉ khi*
$$(x - a)^p \equiv x^p - a \pmod p.$$

Chứng minh định lí này không khó, xin dành cho bạn đọc.

Có thể sẽ có những cải tiến đối với thuật toán của Agrawal, Kayal và Saxena. *"Hãy để một năm cho các nhà lí thuyết về số nghiên cứu thuật toán đó. Sẽ có những kết quả mới"*, Chris K. Caldwell, trường đại học Tennesse ở Martin nói.

Các bạn thích tìm tòi về số nguyên tố có thể tìm hiểu thêm trên trang WEB của các nhà tin học Ấn Độ: `http://www.cse.iitk.ac.in/news/primality.pdf`.
