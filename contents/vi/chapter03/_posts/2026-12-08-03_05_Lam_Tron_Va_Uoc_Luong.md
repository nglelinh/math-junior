---
layout: post
title: "Làm tròn và ước lượng"
chapter: '03'
order: 5
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Quy tắc làm tròn số nguyên, số thập phân đến một hàng cho trước và ứng dụng ước lượng kết quả khi mua sắm, tính nhẩm."
---

Khi tính tiền đi siêu thị với các món hàng giá $19\,900$ đồng, $41\,200$ đồng và $28\,500$ đồng, ta thường nhẩm nhanh $20\,000 + 40\,000 + 30\,000 = 90\,000$ đồng để kiểm tra xem mang $100\,000$ đồng có đủ không. Đó chính là **làm tròn** và **ước lượng**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng hàng làm tròn (hàng chục, hàng trăm, hàng phần mười, hàng phần trăm,...);
- áp dụng quy tắc làm tròn cho cả phần nguyên và phần thập phân;
- ước lượng nhanh kết quả phép tính để kiểm tra sai sót khi tính toán.

</div>

## Quy tắc làm tròn số

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Làm tròn số đến một hàng cho trước).** Để làm tròn một số đến một hàng xác định (gọi là **hàng quy tròn**), ta nhìn chữ số đứng **ngay bên phải** hàng quy tròn:

- Nếu chữ số đó **nhỏ hơn $5$** ($0, 1, 2, 3, 4$): **giữ nguyên** chữ số ở hàng quy tròn.
- Nếu chữ số đó **lớn hơn hoặc bằng $5$** ($5, 6, 7, 8, 9$): **cộng thêm $1$** vào chữ số ở hàng quy tròn (nhớ sang trái nếu là $9$).

Sau đó:
- Các chữ số bên phải hàng quy tròn thuộc **phần nguyên** thì thay bằng chữ số $0$.
- Các chữ số bên phải hàng quy tròn thuộc **phần thập phân** thì bỏ đi.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
- Làm tròn $3\,472$ đến hàng trăm: hàng quy tròn là $4$, chữ số bên phải là $7 \ge 5 \implies 3\,500$.
- Làm tròn $18{,}436$ đến hàng phần mười: hàng quy tròn là $4$, chữ số bên phải là $3 < 5 \implies 18{,}4$.
- Làm tròn $-7{,}962$ đến hàng phần mười: làm tròn phần số $7{,}962$ được $8{,}0$ (vì $6 \ge 5$, tăng $9$ thêm $1$ nhớ $1$ sang $7$), nên kết quả là $-8{,}0$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý.** Khi đề bài yêu cầu làm tròn đến hàng phần mười số $-7{,}962$, viết $-8{,}0$ (giữ chữ số $0$ sau dấu phẩy) cho thấy độ chính xác đến hàng phần mười, dù giá trị bằng $-8$.
</div>

## Ước lượng kết quả

Khi ước lượng kết quả một phép tính phức tạp, ta làm tròn từng số hạng hoặc thừa số đến hàng thích hợp (thường là hàng lớn nhất hoặc hàng đơn vị) rồi tính nhẩm. Nhờ đó ta phát hiện ngay nếu bấm máy tính nhầm hàng chục lần hoặc sai dấu phẩy.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Ước lượng kết quả phép tính $29{,}8 \cdot 4{,}12$ và đối chiếu với kết quả bấm máy $1227{,}76$.

- Làm tròn đến hàng đơn vị: $29{,}8 \approx 30$ và $4{,}12 \approx 4$.
- Tích ước lượng: $30 \cdot 4 = 120$.
- Vì $1227{,}76$ lớn gấp $10$ lần $120$ nên kết quả bấm máy chắc chắn bị lệch dấu phẩy (kết quả đúng là $122{,}776$).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Làm tròn số $125{,}648$ đến: a) hàng đơn vị; b) hàng phần trăm.

<details>
<summary>Đáp án</summary>

a) Chữ số phần mười là $6 \ge 5 \implies 126$.
b) Chữ số phần nghìn là $8 \ge 5 \implies 125{,}65$.

</details>

**Bài tập 2 (Thông hiểu).** Dân số một thành phố là $8\,942\,310$ người. Làm tròn số dân này đến hàng trăm nghìn.

<details>
<summary>Đáp án</summary>

Hàng trăm nghìn là chữ số $9$, chữ số bên phải là $4 < 5$ nên giữ nguyên $9$ và thay các chữ số bên phải bằng $0$: kết quả là $8\,900\,000$ người.

</details>

**Bài tập 3 (Vận dụng).** Bạn An muốn mua $4$ quyển vở giá $11\,800$ đồng/quyển và $3$ cây bút giá $5\,200$ đồng/cây. Hãy ước lượng tổng số tiền để xem $65\,000$ đồng có đủ trả không.

<details>
<summary>Đáp án</summary>

Làm tròn lên/đến hàng nghìn: $11\,800 \approx 12\,000$ và $5\,200 \approx 5\,000$.
Tổng tiền ước lượng: $4 \cdot 12\,000 + 3 \cdot 5\,000 = 48\,000 + 15\,000 = 63\,000$ đồng.
(Tính chính xác: $4 \cdot 11\,800 + 3 \cdot 5\,200 = 47\,200 + 15\,600 = 62\,800$ đồng $< 65\,000$ đồng, nên $65\,000$ đồng đủ trả.)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhìn chữ số ngay bên phải hàng quy tròn: nhỏ hơn $5$ thì giữ nguyên, từ $5$ trở lên thì cộng $1$.
- Phần nguyên bên phải thay bằng $0$; phần thập phân bên phải bỏ đi.
- Ước lượng trước khi tính hoặc sau khi bấm máy giúp phát hiện nhanh lỗi đặt nhầm dấu phẩy.
</div>
